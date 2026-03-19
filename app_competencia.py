"""
Issue #2: Análisis de Competencia - Benchmarking de Mercado
Aplicación Dash completa para dashboard competitivo
"""

import dash
from dash import dcc, html, Input, Output, State
import pandas as pd
import numpy as np
from datetime import datetime
import json
import io

from competitive_analysis import CompetitiveAnalyzer, create_competitive_dashboard, register_callbacks

# Inicializar aplicación
app = dash.Dash(__name__, suppress_callback_exceptions=True)
app.title = "Análisis de Competencia - BI MVP"

# Crear dashboard y analizador
layout, analyzer = create_competitive_dashboard()
app.layout = layout

# Registrar callbacks
register_callbacks(app, analyzer)

if __name__ == '__main__':
    print("Iniciando Dashboard de Análisis de Competencia - MVP BI")
    print("Issue #2: Análisis de Competencia - Benchmarking de Mercado")
    print("Acceso: http://127.0.0.1:8051")
    app.run_server(debug=True, port=8051)
