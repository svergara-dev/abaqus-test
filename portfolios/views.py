from django.shortcuts import render

from portfolios.models import Portfolio


def portfolio_chart_view(request):
    """View that renders the portfolio chart page with Plotly charts."""
    portfolios = Portfolio.objects.all()
    portfolio_id = request.GET.get("id", portfolios.first().id if portfolios.exists() else 1)
    fecha_inicio = request.GET.get("fecha_inicio", "2022-02-15")
    fecha_fin = request.GET.get("fecha_fin", "2023-02-16")

    context = {
        "portfolios": portfolios,
        "selected_portfolio_id": int(portfolio_id),
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
    }
    return render(request, "portfolios/portfolio_chart.html", context)
