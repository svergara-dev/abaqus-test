# Portfolio Tracker

Django-based investment portfolio tracker. Load asset prices from Excel, compute portfolio weights/values over time, expose via REST API, and visualize with Plotly charts.

## Tech Stack

- Python 3.x, Django, Django REST Framework
- SQLite3 (development)
- openpyxl, pandas, Plotly
- pytest-django, factory_boy

## Setup

1. Create virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Load data: `python manage.py load_data`
5. Run server: `python manage.py runserver`

## API Endpoints

| Method | Endpoint               | Description                                   |
| ------ | ---------------------- | --------------------------------------------- |
| GET    | `/api/portfolio/<id>/` | Get portfolio value and weights by date range |

**Query params:** `fecha_inicio`, `fecha_fin` (YYYY-MM-DD)

### Example

```bash
curl "http://127.0.0.1:8000/api/portfolio/1/?fecha_inicio=2022-02-15&fecha_fin=2022-02-20"
```

**Response:**
```json
{
  "portfolio": "Portfolio 1",
  "portfolio_id": 1,
  "start_date": "2022-02-15",
  "end_date": "2022-02-20",
  "data": [
    {
      "date": "2022-02-15",
      "value": 1000000000.0,
      "weights": [
        {"asset": "EEUU", "weight": 0.28},
        {"asset": "Europa", "weight": 0.087}
      ]
    }
  ]
}
```

## Charts

Access: `http://127.0.0.1:8000/portfolio/chart/`

Features:

- Portfolio selector
- Date range selector
- Line chart for portfolio value (V_t)
- Stacked area chart for asset weights (w_i,t)

## Data Structure

- **Weights sheet:** Initial weights (w_i,0) for 2 portfolios × 17 assets
- **Prices sheet:** Daily prices (P_i,t) for 17 assets from 15/02/22 to 16/02/23

## Business Logic

- `V_t = Σ(x_i,t)` — Portfolio value
- `x_i,t = p_i,t × c_i,t` — Asset amount
- `w_i,t = x_i,t / V_t` — Asset weight
- `C_i,0 = (w_i,0 × V_0) / P_i,0` — Initial quantity

## Testing

```bash
pytest portfolios/tests/ -v
```

## Project Structure

```
abaqus-test/
├── manage.py
├── portfolio_project/
│   ├── settings.py
│   └── urls.py
├── portfolios/
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── apps.py
│   ├── api/
│   │   ├── urls.py
│   │   ├── views.py
│   │   └── serializers.py
│   ├── selectors/
│   ├── actions/
│   ├── management/
│   │   └── commands/
│   │       └── load_data.py
│   ├── templates/
│   └── tests/
│       ├── factories.py
│       ├── api/
│       ├── selectors/
│       ├── models/
│       └── management/
├── data/
│   └── datos.xlsx
└── requirements.txt
```
