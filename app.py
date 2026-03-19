"""
MVP Business Intelligence Dashboard
Issue #1: Dashboard Ejecutivo - Visualización de KPIs de Negocio
"""

import dash
from dash import dcc, html, Input, Output, State
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import base64
import io

# Inicializar la aplicación Dash
app = dash.Dash(__name__, suppress_callback_exceptions=True)
app.title = "Dashboard Ejecutivo - BI MVP"

# Datos de ejemplo para el MVP
def generate_sample_data():
    """Genera datos simulados para el dashboard"""
    np.random.seed(42)
    
    # Datos de ventas mensuales
    months = pd.date_range(start='2025-01-01', end='2026-03-01', freq='M')
    ventas = np.random.uniform(50000, 150000, len(months)) * np.linspace(0.8, 1.2, len(months))
    
    # Datos por categoría
    categorias = ['Electrónica', 'Moda', 'Hogar', 'Deportes', 'Alimentación']
    datos_categoria = []
    for cat in categorias:
        for mes in months:
            datos_categoria.append({
                'fecha': mes,
                'categoria': cat,
                'ventas': np.random.uniform(10000, 30000),
                'unidades': np.random.randint(100, 500)
            })
    
    return pd.DataFrame(ventas, index=months, columns=['ventas']), pd.DataFrame(datos_categoria)

# Crear datos de ejemplo
df_ventas, df_categoria = generate_sample_data()

# Layout del Dashboard
app.layout = html.Div([
    # Header
    html.Div([
        html.H1("Dashboard Ejecutivo - KPIs de Negocio", 
                style={'textAlign': 'center', 'color': '#2c3e50', 'margin': '20px'}),
        html.P("Business Intelligence MVP - Issue #1", 
               style={'textAlign': 'center', 'color': '#7f8c8d'})
    ], style={'backgroundColor': '#ecf0f1', 'padding': '20px'}),
    
    # Filtros
    html.Div([
        html.Div([
            html.Label("Período:"),
            dcc.Dropdown(
                id='period-filter',
                options=[
                    {'label': 'Mensual', 'value': 'monthly'},
                    {'label': 'Trimestral', 'value': 'quarterly'},
                    {'label': 'Anual', 'value': 'yearly'}
                ],
                value='monthly',
                clearable=False
            )
        ], style={'width': '25%', 'display': 'inline-block', 'margin': '10px'}),
        
        html.Div([
            html.Label("Categoría:"),
            dcc.Dropdown(
                id='category-filter',
                options=[{'label': cat, 'value': cat} for cat in df_categoria['categoria'].unique()],
                value=None,
                placeholder='Todas las categorías',
                clearable=True
            )
        ], style={'width': '25%', 'display': 'inline-block', 'margin': '10px'}),
        
        html.Div([
            html.Button("Exportar CSV", id='export-btn', n_clicks=0,
                       style={'backgroundColor': '#3498db', 'color': 'white', 
                              'padding': '10px 20px', 'border': 'none', 'cursor': 'pointer'})
        ], style={'width': '25%', 'display': 'inline-block', 'margin': '10px', 'textAlign': 'center'}),
        
        html.Div([
            html.Button("Exportar Excel", id='export-xlsx-btn', n_clicks=0,
                       style={'backgroundColor': '#27ae60', 'color': 'white', 
                              'padding': '10px 20px', 'border': 'none', 'cursor': 'pointer'})
        ], style={'width': '25%', 'display': 'inline-block', 'margin': '10px', 'textAlign': 'center'})
    ], style={'padding': '20px', 'backgroundColor': '#ffffff', 'margin': '20px', 'borderRadius': '5px'}),
    
    # KPIs Principales
    html.Div([
        html.Div([
            html.H3("Ventas Totales", style={'color': '#7f8c8d'}),
            html.H2(id='kpi-ventas', style={'color': '#2c3e50'}),
            html.P(id='kpi-ventas-delta', style={'color': '#27ae60'})
        ], style={'width': '30%', 'display': 'inline-block', 'padding': '20px', 
                  'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                  'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'}),
        
        html.Div([
            html.H3("Crecimiento Mensual", style={'color': '#7f8c8d'}),
            html.H2(id='kpi-crecimiento', style={'color': '#2c3e50'}),
            html.P(id='kpi-crecimiento-delta', style={'color': '#27ae60'})
        ], style={'width': '30%', 'display': 'inline-block', 'padding': '20px', 
                  'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                  'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'}),
        
        html.Div([
            html.H3("Unidades Activas", style={'color': '#7f8c8d'}),
            html.H2(id='kpi-unidades', style={'color': '#2c3e50'}),
            html.P(id='kpi-unidades-delta', style={'color': '#27ae60'})
        ], style={'width': '30%', 'display': 'inline-block', 'padding': '20px', 
                  'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                  'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
    ], style={'padding': '20px'}),
    
    # Gráficos
    html.Div([
        html.Div([
            dcc.Graph(id='ventas-timeline')
        ], style={'width': '50%', 'display': 'inline-block'}),
        
        html.Div([
            dcc.Graph(id='categoria-pie')
        ], style={'width': '50%', 'display': 'inline-block'})
    ], style={'padding': '20px'}),
    
    html.Div([
        dcc.Graph(id='categoria-bar')
    ], style={'padding': '20px'}),
    
    # Componente para descarga
    dcc.Download(id='download-data'),
    
    # Footer
    html.Div([
        html.P("Dashboard desarrollado para MVP Business Intelligence", 
               style={'textAlign': 'center', 'padding': '20px', 'color': '#7f8c8d'})
    ])
])

# Callbacks para actualizar KPIs y gráficos
@app.callback(
    [Output('kpi-ventas', 'children'),
     Output('kpi-ventas-delta', 'children'),
     Output('kpi-crecimiento', 'children'),
     Output('kpi-crecimiento-delta', 'children'),
     Output('kpi-unidades', 'children'),
     Output('kpi-unidades-delta', 'children')],
    [Input('period-filter', 'value'),
     Input('category-filter', 'value')]
)
def update_kpis(period, category):
    """Actualiza los KPIs principales según los filtros"""
    # Filtrar datos
    df_filtered = df_categoria.copy()
    if category:
        df_filtered = df_filtered[df_filtered['categoria'] == category]
    
    # Agrupar por período
    if period == 'monthly':
        df_filtered['periodo'] = df_filtered['fecha'].dt.to_period('M').astype(str)
    elif period == 'quarterly':
        df_filtered['periodo'] = df_filtered['fecha'].dt.to_period('Q').astype(str)
    else:
        df_filtered['periodo'] = df_filtered['fecha'].dt.to_period('Y').astype(str)
    
    # Calcular KPIs
    ventas_totales = df_filtered['ventas'].sum()
    unidades_totales = df_filtered['unidades'].sum()
    
    # Crecimiento mensual (comparando últimos 2 períodos)
    periodos = df_filtered.groupby('periodo')['ventas'].sum().sort_index()
    if len(periodos) >= 2:
        crecimiento = ((periodos.iloc[-1] - periodos.iloc[-2]) / periodos.iloc[-2]) * 100
    else:
        crecimiento = 0
    
    return (
        f"€{ventas_totales:,.0f}",
        f"+{crecimiento:.1f}% vs período anterior",
        f"{crecimiento:.1f}%",
        f"{'↑' if crecimiento > 0 else '↓'} {abs(crecimiento):.1f}%",
        f"{unidades_totales:,}",
        f"+{np.random.randint(50, 200):,} unidades"
    )

@app.callback(
    Output('ventas-timeline', 'figure'),
    [Input('period-filter', 'value'),
     Input('category-filter', 'value')]
)
def update_ventas_timeline(period, category):
    """Actualiza el gráfico de línea de ventas"""
    df_filtered = df_categoria.copy()
    if category:
        df_filtered = df_filtered[df_filtered['categoria'] == category]
    
    # Agrupar por fecha
    df_grouped = df_filtered.groupby(df_filtered['fecha'].dt.to_period(period.capitalize()))['ventas'].sum().reset_index()
    df_grouped['fecha'] = df_grouped['fecha'].dt.to_timestamp()
    
    fig = px.line(df_grouped, x='fecha', y='ventas', 
                  title='Evolución de Ventas por Período',
                  labels={'ventas': 'Ventas (€)', 'fecha': 'Fecha'})
    fig.update_layout(template='plotly_white', height=400)
    return fig

@app.callback(
    Output('categoria-pie', 'figure'),
    [Input('category-filter', 'value')]
)
def update_categoria_pie(category):
    """Actualiza el gráfico de torta por categoría"""
    df_filtered = df_categoria.copy()
    if category:
        df_filtered = df_filtered[df_filtered['categoria'] == category]
    
    df_pie = df_filtered.groupby('categoria')['ventas'].sum().reset_index()
    
    fig = px.pie(df_pie, values='ventas', names='categoria', 
                 title='Distribución de Ventas por Categoría')
    fig.update_layout(template='plotly_white', height=400)
    return fig

@app.callback(
    Output('categoria-bar', 'figure'),
    [Input('period-filter', 'value'),
     Input('category-filter', 'value')]
)
def update_categoria_bar(period, category):
    """Actualiza el gráfico de barras comparativo"""
    df_filtered = df_categoria.copy()
    if category:
        df_filtered = df_filtered[df_filtered['categoria'] == category]
    
    df_bar = df_filtered.groupby('categoria')['ventas'].sum().reset_index()
    
    fig = px.bar(df_bar, x='categoria', y='ventas', 
                 title='Ventas Totales por Categoría',
                 labels={'ventas': 'Ventas (€)', 'categoria': 'Categoría'})
    fig.update_layout(template='plotly_white', height=400)
    return fig

@app.callback(
    Output('download-data', 'data'),
    [Input('export-btn', 'n_clicks'),
     Input('export-xlsx-btn', 'n_clicks')],
    [State('period-filter', 'value'),
     State('category-filter', 'value')]
)
def export_data(csv_clicks, xlsx_clicks, period, category):
    """Exporta datos a CSV o Excel"""
    ctx = dash.callback_context
    if not ctx.triggered:
        return dash.no_update
    
    trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    # Filtrar datos
    df_filtered = df_categoria.copy()
    if category:
        df_filtered = df_filtered[df_filtered['categoria'] == category]
    
    if period == 'monthly':
        df_filtered['periodo'] = df_filtered['fecha'].dt.to_period('M').astype(str)
    elif period == 'quarterly':
        df_filtered['periodo'] = df_filtered['fecha'].dt.to_period('Q').astype(str)
    else:
        df_filtered['periodo'] = df_filtered['fecha'].dt.to_period('Y').astype(str)
    
    if trigger_id == 'export-btn':
        # Exportar CSV
        csv_buffer = io.StringIO()
        df_filtered.to_csv(csv_buffer, index=False)
        return dict(content=csv_buffer.getvalue(), filename='dashboard_data.csv')
    elif trigger_id == 'export-xlsx-btn':
        # Exportar Excel
        excel_buffer = io.BytesIO()
        df_filtered.to_excel(excel_buffer, index=False)
        return dict(content=excel_buffer.getvalue(), filename='dashboard_data.xlsx')
    
    return dash.no_update

if __name__ == '__main__':
    print("Iniciando Dashboard Ejecutivo - MVP BI")
    print("Issue #1: Dashboard Ejecutivo - Visualización de KPIs de Negocio")
    print("Acceso: http://127.0.0.1:8050")
    app.run_server(debug=True, port=8050)
