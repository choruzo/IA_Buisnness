"""
Issue #2: Análisis de Competencia - Benchmarking de Mercado
Módulo para análisis competitivo y benchmarking
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from dash import html, dcc, Input, Output, State
import json


class CompetitiveAnalyzer:
    """Analizador de competencia para benchmarking de mercado"""
    
    def __init__(self):
        self.competitors_data = self._generate_sample_data()
        self.alerts = []
        
    def _generate_sample_data(self):
        """Genera datos simulados de competencia"""
        np.random.seed(42)
        
        competidores = ['Nuestra Empresa', 'Competidor A', 'Competidor B', 'Competidor C', 'Competidor D']
        sectores = ['Electrónica', 'Moda', 'Hogar', 'Deportes', 'Alimentación']
        
        data = []
        for competitor in competidores:
            for sector in sectores:
                for month in pd.date_range(start='2025-01-01', end='2026-03-01', freq='M'):
                    # Nuestra empresa tiene crecimiento mayor
                    if competitor == 'Nuestra Empresa':
                        growth_factor = 1.15
                    else:
                        growth_factor = np.random.uniform(0.95, 1.1)
                    
                    data.append({
                        'fecha': month,
                        'competidor': competitor,
                        'sector': sector,
                        'ventas': np.random.uniform(30000, 120000) * growth_factor,
                        'cuota_mercado': np.random.uniform(5, 30),
                        'crecimiento_mensual': np.random.uniform(-5, 20),
                        'nuevos_productos': np.random.randint(0, 5),
                        'inversion_marketing': np.random.uniform(10000, 50000)
                    })
        
        return pd.DataFrame(data)
    
    def get_comparative_panel(self, period='monthly', sector=None):
        """Obtiene panel comparativo de métricas vs competencia"""
        df = self.competitors_data.copy()
        
        if sector:
            df = df[df['sector'] == sector]
        
        # Agrupar por competidor
        df_grouped = df.groupby('competidor').agg({
            'ventas': 'sum',
            'cuota_mercado': 'mean',
            'crecimiento_mensual': 'mean',
            'nuevos_productos': 'sum',
            'inversion_marketing': 'sum'
        }).round(2)
        
        return df_grouped
    
    def get_market_share_analysis(self, sector=None):
        """Análisis de cuota de mercado por sector"""
        df = self.competitors_data.copy()
        
        if sector:
            df = df[df['sector'] == sector]
        
        market_share = df.groupby(['competidor', 'sector'])['cuota_mercado'].mean().reset_index()
        return market_share
    
    def identify_competitive_trends(self, window_months=3):
        """Identifica tendencias competitivas"""
        df = self.competitors_data.copy()
        
        # Análisis de tendencias por competidor
        trends = []
        for competitor in df['competidor'].unique():
            comp_data = df[df['competidor'] == competitor].groupby('fecha')['ventas'].sum().reset_index()
            
            # Calcular tendencia (últimos window_months meses)
            if len(comp_data) >= window_months:
                recent = comp_data.tail(window_months)['ventas'].values
                previous = comp_data.iloc[-window_months-1:-1]['ventas'].values if len(comp_data) > window_months else recent
                
                trend_growth = ((recent.mean() - previous.mean()) / previous.mean()) * 100 if previous.mean() > 0 else 0
                
                trends.append({
                    'competidor': competitor,
                    'tendencia': 'creciente' if trend_growth > 5 else 'decreciente' if trend_growth < -5 else 'estable',
                    'crecimiento': round(trend_growth, 2),
                    'ventas_promedio': round(recent.mean(), 2)
                })
        
        return trends
    
    def generate_strategic_alerts(self):
        """Genera alertas de movimientos estratégicos de competidores"""
        alerts = []
        
        # Detectar competidores con crecimiento anormal
        trends = self.identify_competitive_trends()
        for trend in trends:
            if trend['competidor'] != 'Nuestra Empresa' and trend['crecimiento'] > 15:
                alerts.append({
                    'tipo': 'crecimiento_agresivo',
                    'competidor': trend['competidor'],
                    'mensaje': f"{trend['competidor']} muestra crecimiento agresivo de {trend['crecimiento']}%",
                    'nivel': 'alto' if trend['crecimiento'] > 20 else 'medio',
                    'fecha': datetime.now().strftime('%Y-%m-%d')
                })
        
        # Detectar lanzamientos de productos
        df = self.competitors_data.copy()
        product_launches = df.groupby('competidor')['nuevos_productos'].sum()
        for competitor, count in product_launches.items():
            if competitor != 'Nuestra Empresa' and count >= 15:
                alerts.append({
                    'tipo': 'lanzamiento_productos',
                    'competidor': competitor,
                    'mensaje': f"{competitor} ha lanzado {count} nuevos productos",
                    'nivel': 'medio',
                    'fecha': datetime.now().strftime('%Y-%m-%d')
                })
        
        # Detectar cambios en cuota de mercado
        market_share = self.get_market_share_analysis()
        for competitor in market_share['competidor'].unique():
            if competitor != 'Nuestra Empresa':
                comp_share = market_share[market_share['competidor'] == competitor]['cuota_mercado'].mean()
                our_share = market_share[market_share['competidor'] == 'Nuestra Empresa']['cuota_mercado'].mean()
                
                if comp_share > our_share * 1.2:
                    alerts.append({
                        'tipo': 'ventaja_competitiva',
                        'competidor': competitor,
                        'mensaje': f"{competitor} tiene ventaja significativa en cuota de mercado",
                        'nivel': 'alto',
                        'fecha': datetime.now().strftime('%Y-%m-%d')
                    })
        
        self.alerts = alerts
        return alerts
    
    def generate_weekly_report(self, output_format='dict'):
        """Genera reporte automatizado semanal"""
        report = {
            'fecha_generacion': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'periodo': 'Semana ' + datetime.now().strftime('%W'),
            'resumen_ejecutivo': {
                'total_competidores': len(self.competitors_data['competidor'].unique()),
                'sectores_analizados': len(self.competitors_data['sector'].unique()),
                'alertas_activas': len(self.generate_strategic_alerts())
            },
            'panel_comparativo': self.get_comparative_panel().to_dict(),
            'tendencias': self.identify_competitive_trends(),
            'alertas': self.alerts,
            'recomendaciones': self._generate_recommendations()
        }
        
        if output_format == 'json':
            return json.dumps(report, indent=2, default=str)
        return report
    
    def _generate_recommendations(self):
        """Genera recomendaciones estratégicas basadas en el análisis"""
        recommendations = []
        
        trends = self.identify_competitive_trends()
        our_trend = next((t for t in trends if t['competidor'] == 'Nuestra Empresa'), None)
        
        if our_trend and our_trend['tendencia'] == 'decreciente':
            recommendations.append({
                'prioridad': 'alta',
                'area': 'ventas',
                'recomendacion': 'Implementar estrategias de crecimiento urgente'
            })
        
        alerts = self.generate_strategic_alerts()
        high_alerts = [a for a in alerts if a['nivel'] == 'alto']
        
        if len(high_alerts) >= 2:
            recommendations.append({
                'prioridad': 'alta',
                'area': 'estrategia',
                'recomendacion': 'Revisar estrategia competitiva ante amenazas significativas'
            })
        
        if not recommendations:
            recommendations.append({
                'prioridad': 'media',
                'area': 'optimizacion',
                'recomendacion': 'Continuar monitoreo y optimizar ventajas competitivas'
            })
        
        return recommendations


# Funciones para crear componentes Dash
def create_competitive_dashboard():
    """Crea el layout del dashboard de competencia"""
    analyzer = CompetitiveAnalyzer()
    
    layout = html.Div([
        # Header
        html.Div([
            html.H1("Análisis de Competencia - Benchmarking", 
                    style={'textAlign': 'center', 'color': '#2c3e50', 'margin': '20px'}),
            html.P("Issue #2: MVP - Análisis de Competencia", 
                   style={'textAlign': 'center', 'color': '#7f8c8d'})
        ], style={'backgroundColor': '#ecf0f1', 'padding': '20px'}),
        
        # Filtros
        html.Div([
            html.Div([
                html.Label("Sector:"),
                dcc.Dropdown(
                    id='sector-filter',
                    options=[{'label': s, 'value': s} for s in analyzer.competitors_data['sector'].unique()],
                    value=None,
                    placeholder='Todos los sectores',
                    clearable=True
                )
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px'}),
            
            html.Div([
                html.Button("Generar Reporte Semanal", id='report-btn', n_clicks=0,
                           style={'backgroundColor': '#9b59b6', 'color': 'white', 
                                  'padding': '10px 20px', 'border': 'none', 'cursor': 'pointer'})
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px', 'textAlign': 'center'}),
            
            html.Div([
                html.Button("Ver Alertas", id='alerts-btn', n_clicks=0,
                           style={'backgroundColor': '#e74c3c', 'color': 'white', 
                                  'padding': '10px 20px', 'border': 'none', 'cursor': 'pointer'})
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px', 'textAlign': 'center'})
        ], style={'padding': '20px', 'backgroundColor': '#ffffff', 'margin': '20px', 'borderRadius': '5px'}),
        
        # Panel Comparativo
        html.Div([
            html.H2("Panel Comparativo de Competencia", style={'color': '#2c3e50', 'margin': '20px'}),
            html.Div(id='comparative-panel', style={'padding': '20px'})
        ]),
        
        # Cuota de Mercado
        html.Div([
            html.Div([
                dcc.Graph(id='market-share-pie')
            ], style={'width': '50%', 'display': 'inline-block'}),
            
            html.Div([
                dcc.Graph(id='market-share-bar')
            ], style={'width': '50%', 'display': 'inline-block'})
        ], style={'padding': '20px'}),
        
        # Tendencias
        html.Div([
            html.H2("Tendencias Competitivas", style={'color': '#2c3e50', 'margin': '20px'}),
            dcc.Graph(id='trends-line')
        ]),
        
        # Alertas
        html.Div(id='alerts-section', style={'padding': '20px', 'display': 'none'}),
        
        # Reporte
        html.Div(id='report-section', style={'padding': '20px', 'display': 'none'}),
        
        # Descarga de reporte
        dcc.Download(id='download-report')
    ])
    
    return layout, analyzer


def register_callbacks(app, analyzer):
    """Registra los callbacks para el dashboard de competencia"""
    
    @app.callback(
        Output('comparative-panel', 'children'),
        [Input('sector-filter', 'value')]
    )
    def update_comparative_panel(sector):
        """Actualiza el panel comparativo"""
        df = analyzer.get_comparative_panel(sector=sector)
        
        cards = []
        for competitor in df.index:
            color = '#3498db' if competitor == 'Nuestra Empresa' else '#95a5a6'
            cards.append(
                html.Div([
                    html.H3(competitor, style={'color': color}),
                    html.P(f"Ventas: €{df.loc[competitor, 'ventas']:,.0f}"),
                    html.P(f"Cuota Mercado: {df.loc[competitor, 'cuota_mercado']}%"),
                    html.P(f"Crecimiento: {df.loc[competitor, 'crecimiento_mensual']}%"),
                    html.P(f"Nuevos Productos: {int(df.loc[competitor, 'nuevos_productos'])}")
                ], style={'width': '18%', 'display': 'inline-block', 'padding': '15px', 
                          'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                          'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)',
                          'borderLeft': f'4px solid {color}'})
            )
        
        return cards
    
    @app.callback(
        Output('market-share-pie', 'figure'),
        [Input('sector-filter', 'value')]
    )
    def update_market_share_pie(sector):
        """Actualiza gráfico de torta de cuota de mercado"""
        df = analyzer.get_market_share_analysis(sector=sector)
        df_pie = df.groupby('competidor')['cuota_mercado'].mean().reset_index()
        
        fig = px.pie(df_pie, values='cuota_mercado', names='competidor', 
                     title='Cuota de Mercado por Competidor')
        fig.update_layout(template='plotly_white', height=400)
        return fig
    
    @app.callback(
        Output('market-share-bar', 'figure'),
        [Input('sector-filter', 'value')]
    )
    def update_market_share_bar(sector):
        """Actualiza gráfico de barras de cuota de mercado"""
        df = analyzer.get_market_share_analysis(sector=sector)
        df_bar = df.groupby(['sector', 'competidor'])['cuota_mercado'].mean().reset_index()
        
        fig = px.bar(df_bar, x='sector', y='cuota_mercado', color='competidor',
                     title='Cuota de Mercado por Sector',
                     barmode='group',
                     labels={'cuota_mercado': 'Cuota (%)', 'sector': 'Sector'})
        fig.update_layout(template='plotly_white', height=400)
        return fig
    
    @app.callback(
        Output('trends-line', 'figure'),
        [Input('sector-filter', 'value')]
    )
    def update_trends_line(sector):
        """Actualiza gráfico de tendencias"""
        df = analyzer.competitors_data.copy()
        if sector:
            df = df[df['sector'] == sector]
        
        df_trends = df.groupby(['competidor', 'fecha'])['ventas'].sum().reset_index()
        
        fig = px.line(df_trends, x='fecha', y='ventas', color='competidor',
                      title='Evolución de Ventas por Competidor',
                      labels={'ventas': 'Ventas (€)', 'fecha': 'Fecha'})
        fig.update_layout(template='plotly_white', height=400)
        return fig
    
    @app.callback(
        Output('alerts-section', 'children'),
        Output('alerts-section', 'style'),
        [Input('alerts-btn', 'n_clicks')]
    )
    def show_alerts(n_clicks):
        """Muestra alertas de movimientos estratégicos"""
        if n_clicks and n_clicks % 2 == 1:
            alerts = analyzer.generate_strategic_alerts()
            
            alert_cards = []
            for alert in alerts:
                color = '#e74c3c' if alert['nivel'] == 'alto' else '#f39c12'
                alert_cards.append(
                    html.Div([
                        html.H4(f"⚠️ {alert['tipo'].replace('_', ' ').title()}", 
                               style={'color': color}),
                        html.P(f"Competidor: {alert['competidor']}"),
                        html.P(alert['mensaje']),
                        html.P(f"Nivel: {alert['nivel'].upper()}", 
                              style={'fontWeight': 'bold'}),
                        html.P(f"Fecha: {alert['fecha']}")
                    ], style={'width': '30%', 'display': 'inline-block', 'padding': '15px', 
                              'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                              'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)',
                              'borderLeft': f'4px solid {color}'})
                )
            
            if not alert_cards:
                alert_cards = [html.P("No hay alertas activas", style={'textAlign': 'center'})]
            
            return html.Div(alert_cards), {'display': 'block', 'padding': '20px', 'backgroundColor': '#ffeaa7'}
        else:
            return None, {'display': 'none'}
    
    @app.callback(
        Output('report-section', 'children'),
        Output('report-section', 'style'),
        Output('download-report', 'data'),
        [Input('report-btn', 'n_clicks')]
    )
    def show_report(n_clicks):
        """Muestra y permite descargar reporte semanal"""
        if n_clicks and n_clicks % 2 == 1:
            report = analyzer.generate_weekly_report()
            
            report_content = html.Div([
                html.H2("Reporte Semanal de Competencia", style={'color': '#2c3e50'}),
                html.P(f"Generado: {report['fecha_generacion']}"),
                
                html.H3("Resumen Ejecutivo", style={'color': '#34495e'}),
                html.Ul([
                    html.Li(f"Competidores analizados: {report['resumen_ejecutivo']['total_competidores']}"),
                    html.Li(f"Sectores: {report['resumen_ejecutivo']['sectores_analizados']}"),
                    html.Li(f"Alertas activas: {report['resumen_ejecutivo']['alertas_activas']}")
                ]),
                
                html.H3("Recomendaciones", style={'color': '#34495e'}),
                html.Div([
                    html.Div([
                        html.P(f"Prioridad: {rec['prioridad']}", style={'fontWeight': 'bold'}),
                        html.P(f"Área: {rec['area']}"),
                        html.P(rec['recomendacion'])
                    ], style={'padding': '10px', 'margin': '10px', 'backgroundColor': '#ffffff',
                              'borderRadius': '5px', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
                    for rec in report['recomendaciones']
                ])
            ], style={'padding': '20px', 'backgroundColor': '#ffffff', 'borderRadius': '5px'})
            
            # Preparar descarga JSON
            report_json = analyzer.generate_weekly_report(output_format='json')
            
            return report_content, {'display': 'block', 'padding': '20px'}, dict(content=report_json, filename='reporte_semanal.json')
        else:
            return None, {'display': 'none'}, None
    
    return None


if __name__ == '__main__':
    print("Módulo de Análisis de Competencia - Issue #2")
    analyzer = CompetitiveAnalyzer()
    print(f"Competidores analizados: {len(analyzer.competitors_data['competidor'].unique())}")
    print(f"Sectores: {len(analyzer.competitors_data['sector'].unique())}")
    print(f"Alertas generadas: {len(analyzer.generate_strategic_alerts())}")
