from rest_framework.response import Response
from rest_framework.views import APIView

from portfolios.models import Portfolio
from portfolios.selectors.portfolio import get_portfolio_value

from .serializers import PortfolioResponseSerializer


class PortfolioDataView(APIView):
    """
    API endpoint that returns portfolio value (V_t) and weights (w_i,t)
    for a given date range.

    Query params:
    - fecha_inicio: Start date (YYYY-MM-DD)
    - fecha_fin: End date (YYYY-MM-DD)
    """

    def get(self, request, portfolio_id):
        start_date = request.query_params.get("fecha_inicio")
        end_date = request.query_params.get("fecha_fin")

        if not start_date or not end_date:
            return Response(
                {"error": "fecha_inicio and fecha_fin are required"},
                status=400,
            )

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
