from rest_framework import serializers


class PortfolioFilterSerializer(serializers.Serializer):
    fecha_inicio = serializers.DateField(required=True)
    fecha_fin = serializers.DateField(required=True)


class AssetWeightSerializer(serializers.Serializer):
    asset = serializers.CharField()
    weight = serializers.FloatField()


class PortfolioDataSerializer(serializers.Serializer):
    date = serializers.DateField()
    value = serializers.FloatField()
    weights = AssetWeightSerializer(many=True)


class PortfolioResponseSerializer(serializers.Serializer):
    portfolio = serializers.CharField()
    portfolio_id = serializers.IntegerField()
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    data = PortfolioDataSerializer(many=True)
