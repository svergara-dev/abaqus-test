import factory
from decimal import Decimal

from portfolios.models import Asset, Portfolio, PortfolioAsset, Price


class AssetFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Asset

    name = factory.Sequence(lambda n: f"Asset {n}")


class PortfolioFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Portfolio

    name = factory.Sequence(lambda n: f"Portfolio {n}")
    initial_value = Decimal("1000000000")


class PortfolioAssetFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PortfolioAsset

    portfolio = factory.SubFactory(PortfolioFactory)
    asset = factory.SubFactory(AssetFactory)
    initial_weight = Decimal("0.1")
    initial_quantity = Decimal("1000")


class PriceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Price

    asset = factory.SubFactory(AssetFactory)
    date = factory.LazyFunction(lambda: __import__("datetime").date(2022, 2, 15))
    value = Decimal("100.0")
