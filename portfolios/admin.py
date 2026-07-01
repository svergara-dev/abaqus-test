from django.contrib import admin

from .models import Asset, Portfolio, PortfolioAsset, Price


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ("name", "initial_value")


@admin.register(PortfolioAsset)
class PortfolioAssetAdmin(admin.ModelAdmin):
    list_display = ("portfolio", "asset", "initial_weight", "initial_quantity")
    list_filter = ("portfolio",)


@admin.register(Price)
class PriceAdmin(admin.ModelAdmin):
    list_display = ("asset", "date", "value")
    list_filter = ("asset", "date")
