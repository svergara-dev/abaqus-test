from rest_framework.response import Response
from rest_framework.views import APIView

from portfolios.models import Portfolio
from portfolios.selectors.portfolio import get_portfolio_value

from .serializers import PortfolioFilterSerializer, PortfolioResponseSerializer


class PortfolioDataView(APIView):
    """
    API endpoint that returns portfolio value (V_t) and weights (w_i,t)
    for a given date range.

    Query params:
    - fecha_inicio: Start date (YYYY-MM-DD)
    - fecha_fin: End date (YYYY-MM-DD)
    """

    class FilterSerializer(PortfolioFilterSerializer):
        pass

    def get(self, request, portfolio_id):
        filters_serializer = self.FilterSerializer(data=request.query_params)
        filters_serializer.is_valid(raise_exception=True)

        start_date = filters_serializer.validated_data["fecha_inicio"]
        end_date = filters_serializer.validated_data["fecha_fin"]

        try:
            portfolio = Portfolio.objects.get(id=portfolio_id)
        except Portfolio.DoesNotExist:
            return Response(
                {"error": f"Portfolio with id {portfolio_id} not found"},
                status=404,
            )

        data = get_portfolio_value(
            portfolio_id=portfolio_id,
            start_date=start_date,
            end_date=end_date,
        )

        response_data = {
            "portfolio": portfolio.name,
            "portfolio_id": portfolio.id,
            "start_date": start_date,
            "end_date": end_date,
            "data": data,
        }

        serializer = PortfolioResponseSerializer(response_data)
        return Response(serializer.data)
