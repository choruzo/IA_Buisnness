"""
Issue #3: Detección de Oportunidades - Identificación de Mercado
Aplicación Dash completa para dashboard de oportunidades
"""

import dash
from dash import dcc, html
import pandas as pd
import numpy as np
from datetime import datetime

from opportunity_detection import OpportunityDetector, create_opportunity_dashboard, register_callbacks

# Inicializar aplicación
app = dash.Dash(__name__, suppress_callback_exceptions=True)
app.title = "Detección de Oportunidades - BI MVP"

# Crear dashboard y detector
layout, detector = create_opportunity_dashboard()
app.layout = layout

# Registrar callbacks
register_callbacks(app, detector)

if __name__ == '__main__':
    print("Iniciando Dashboard de Detección de Oportunidades - MVP BI")
    print("Issue #3: Detección de Oportunidades - Identificación de Mercado")
    print("Acceso: http://127.0.0.1:8052")
    app.run_server(debug=True, port=8052)
