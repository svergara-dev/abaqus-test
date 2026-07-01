from django.db import models


class Asset(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    name = models.CharField(max_length=100, unique=True)
    initial_value = models.DecimalField(max_digits=20, decimal_places=2)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class PortfolioAsset(models.Model):
    portfolio = models.ForeignKey(
        Portfolio, on_delete=models.CASCADE, related_name="portfolio_assets"
    )
    asset = models.ForeignKey(
        Asset, on_delete=models.CASCADE, related_name="portfolio_assets"
    )
    initial_weight = models.DecimalField(max_digits=10, decimal_places=6)
    initial_quantity = models.DecimalField(max_digits=20, decimal_places=6)

    class Meta:
        unique_together = ("portfolio", "asset")
        ordering = ["portfolio", "asset"]

    def __str__(self):
        return f"{self.portfolio.name} - {self.asset.name}"


class Price(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="prices")
    date = models.DateField()
    value = models.DecimalField(max_digits=20, decimal_places=6)

    class Meta:
        unique_together = ("asset", "date")
        ordering = ["asset", "date"]

    def __str__(self):
        return f"{self.asset.name} - {self.date}"
