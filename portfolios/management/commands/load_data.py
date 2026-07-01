from decimal import Decimal

import openpyxl
import pandas as pd
from django.core.management.base import BaseCommand
from django.db import transaction

from portfolios.models import Asset, Portfolio, PortfolioAsset, Price


class Command(BaseCommand):
    help = "Load data from datos.xlsx into the database"

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            type=str,
            default="data/datos.xlsx",
            help="Path to the Excel file (default: data/datos.xlsx)",
        )
        parser.add_argument(
            "--initial-value",
            type=str,
            default="1000000000",
            help="Initial portfolio value (default: 1000000000)",
        )

    def handle(self, *args, **options):
        file_path = options["file"]
        initial_value = Decimal(options["initial_value"])

        self.stdout.write(f"Loading data from {file_path}...")

        with transaction.atomic():
            self._load_weights(file_path, initial_value)
            self._load_prices(file_path)
            self._calculate_initial_quantities()

        self.stdout.write(self.style.SUCCESS("Data loaded successfully!"))

    def _load_weights(self, file_path: str, initial_value: Decimal) -> None:
        """Load assets, portfolios and initial weights from the Weights sheet."""
        wb = openpyxl.load_workbook(file_path, data_only=True)
        ws = wb["weights"]

        portfolio1, _ = Portfolio.objects.get_or_create(
            name="Portfolio 1",
            defaults={"initial_value": initial_value},
        )
        portfolio2, _ = Portfolio.objects.get_or_create(
            name="Portfolio 2",
            defaults={"initial_value": initial_value},
        )

        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0] is None:
                continue

            asset_name = row[1].strip()
            weight_p1 = Decimal(str(row[2]).replace(",", "."))
            weight_p2 = Decimal(str(row[3]).replace(",", "."))

            asset, _ = Asset.objects.get_or_create(name=asset_name)

            PortfolioAsset.objects.get_or_create(
                portfolio=portfolio1,
                asset=asset,
                defaults={"initial_weight": weight_p1, "initial_quantity": Decimal("0")},
            )
            PortfolioAsset.objects.get_or_create(
                portfolio=portfolio2,
                asset=asset,
                defaults={"initial_weight": weight_p2, "initial_quantity": Decimal("0")},
            )

        self.stdout.write(f"  Loaded {Asset.objects.count()} assets")
        self.stdout.write(f"  Loaded {Portfolio.objects.count()} portfolios")
        self.stdout.write(f"  Loaded {PortfolioAsset.objects.count()} portfolio-asset relationships")

    def _load_prices(self, file_path: str) -> None:
        """Load daily prices from the Precios sheet."""
        df = pd.read_excel(file_path, sheet_name="Precios", index_col=0)
        df.index = pd.to_datetime(df.index, dayfirst=True)

        assets = {name: asset for name, asset in Asset.objects.values_list("name", "id")}

        price_objects = []
        for date_idx, row in df.iterrows():
            for asset_name, price_value in row.items():
                asset_name = str(asset_name).strip()
                if asset_name in assets and pd.notna(price_value):
                    price_objects.append(
                        Price(
                            asset_id=assets[asset_name],
                            date=date_idx.date(),
                            value=Decimal(str(price_value).replace(",", ".")),
                        )
                    )

        Price.objects.bulk_create(price_objects, ignore_conflicts=True)
        self.stdout.write(f"  Loaded {Price.objects.count()} price records")

    def _calculate_initial_quantities(self) -> None:
        """Calculate initial quantities: C_i,0 = (w_i,0 * V_0) / P_i,0"""
        for portfolio in Portfolio.objects.all():
            for pa in PortfolioAsset.objects.filter(portfolio=portfolio):
                try:
                    initial_price = Price.objects.filter(asset=pa.asset).earliest("date")
                    quantity = (portfolio.initial_value * pa.initial_weight) / initial_price.value
                    pa.initial_quantity = quantity
                    pa.save(update_fields=["initial_quantity"])
                except Price.DoesNotExist:
                    self.stdout.write(
                        self.style.WARNING(
                            f"  No price found for {pa.asset.name}, skipping quantity calculation"
                        )
                    )

        self.stdout.write("  Calculated initial quantities")
