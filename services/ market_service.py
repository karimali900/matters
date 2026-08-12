from services.visualization_service import build_price_chart

def generate_dashboard_data():
    return [
        {
            "name_en": "Oil",
            "name_ar": "النفط",
            "price": 82,
            "chart": build_price_chart([80, 81, 82, 83])
        }
    ]

def generate_dashboard_html():

    return """
    <h1>Intelligence Report</h1>
    """
