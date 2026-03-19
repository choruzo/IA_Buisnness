"""
Issue #3: Detección de Oportunidades - Identificación de Mercado
Módulo para identificación automática de oportunidades de mercado
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import json
import warnings
warnings.filterwarnings('ignore')


class OpportunityDetector:
    """Detector de oportunidades de mercado con scoring y segmentación"""
    
    def __init__(self):
        self.market_data = self._generate_market_data()
        self.opportunities = []
        self.notifications = []
        self.scaler = StandardScaler()
        
    def _generate_market_data(self):
        """Genera datos simulados de mercado"""
        np.random.seed(42)
        
        industrias = ['Tecnología', 'Salud', 'Finanzas', 'Retail', 'Manufactura', 'Energía']
        geografias = ['España', 'México', 'Colombia', 'Argentina', 'Chile', 'Perú']
        
        data = []
        for industria in industrias:
            for geografia in geografias:
                for month in pd.date_range(start='2025-01-01', end='2026-03-01', freq='M'):
                    # Factores de oportunidad
                    crecimiento_demanda = np.random.uniform(-10, 40)
                    saturacion_mercado = np.random.uniform(20, 90)
                    barreras_entrada = np.random.uniform(1, 10)
                    inversion_requerida = np.random.uniform(50000, 500000)
                    roi_potencial = np.random.uniform(5, 35)
                    competencia_intensidad = np.random.uniform(1, 10)
                    tendencia_digital = np.random.uniform(0, 100)
                    regulacion_favorable = np.random.uniform(1, 10)
                    
                    data.append({
                        'fecha': month,
                        'industria': industria,
                        'geografia': geografia,
                        'crecimiento_demanda': crecimiento_demanda,
                        'saturacion_mercado': saturacion_mercado,
                        'barreras_entrada': barreras_entrada,
                        'inversion_requerida': inversion_requerida,
                        'roi_potencial': roi_potencial,
                        'competencia_intensidad': competencia_intensidad,
                        'tendencia_digital': tendencia_digital,
                        'regulacion_favorable': regulacion_favorable,
                        'tamano_mercado': np.random.uniform(1000000, 10000000),
                        'crescimento_yoy': np.random.uniform(-5, 25)
                    })
        
        return pd.DataFrame(data)
    
    def detect_trends(self, window_months=3, threshold_growth=15):
        """Algoritmo de detección de tendencias emergentes"""
        trends = []
        
        for industria in self.market_data['industria'].unique():
            for geografia in self.market_data['geografia'].unique():
                segment = self.market_data[
                    (self.market_data['industria'] == industria) & 
                    (self.market_data['geografia'] == geografia)
                ].sort_values('fecha')
                
                if len(segment) >= window_months:
                    recent = segment.tail(window_months)
                    previous = segment.iloc[-window_months-1:-1] if len(segment) > window_months else recent
                    
                    # Detección de múltiples señales
                    demand_growth = recent['crecimiento_demanda'].mean() - previous['crecimiento_demanda'].mean()
                    digital_trend = recent['tendencia_digital'].mean() - previous['tendencia_digital'].mean()
                    roi_trend = recent['roi_potencial'].mean() - previous['roi_potencial'].mean()
                    
                    # Identificar tendencia emergente
                    is_emerging = (
                        demand_growth > threshold_growth or
                        digital_trend > 20 or
                        (roi_trend > 5 and recent['saturacion_mercado'].mean() < 50)
                    )
                    
                    if is_emerging:
                        trends.append({
                            'industria': industria,
                            'geografia': geografia,
                            'tipo_tendencia': self._classify_trend(demand_growth, digital_trend, roi_trend),
                            'crecimiento_demanda': round(demand_growth, 2),
                            'tendencia_digital': round(digital_trend, 2),
                            'roi_trend': round(roi_trend, 2),
                            'fecha_deteccion': datetime.now().strftime('%Y-%m-%d'),
                            'confiabilidad': self._calculate_confidence(recent)
                        })
        
        return trends
    
    def _classify_trend(self, demand_growth, digital_trend, roi_trend):
        """Clasifica el tipo de tendencia"""
        if digital_trend > 20:
            return 'digitalización'
        elif demand_growth > 20:
            return 'crecimiento_demanda'
        elif roi_trend > 10:
            return 'rentabilidad_emergente'
        else:
            return 'oportunidad_mixta'
    
    def _calculate_confidence(self, recent_data):
        """Calcula confiabilidad de la tendencia"""
        volatility = recent_data['crecimiento_demanda'].std()
        consistency = 100 - min(volatility * 10, 100)
        return round(consistency, 2)
    
    def score_opportunities(self, trends=None):
        """Scoring de oportunidades por potencial/riesgo"""
        if trends is None:
            trends = self.detect_trends()
        
        scored_opportunities = []
        
        for trend in trends:
            # Calcular score de potencial (0-100)
            potencial_score = (
                min(trend['crecimiento_demanda'], 30) * 1.5 +  # Hasta 45 puntos
                min(trend['tendencia_digital'], 30) * 1.0 +    # Hasta 30 puntos
                min(trend['roi_trend'], 15) * 1.5              # Hasta 22.5 puntos
            )
            potencial_score = min(potencial_score, 100)
            
            # Calcular score de riesgo (0-100, menor es mejor)
            segment = self.market_data[
                (self.market_data['industria'] == trend['industria']) & 
                (self.market_data['geografia'] == trend['geografia'])
            ].tail(3)
            
            riesgo_score = (
                segment['saturacion_mercado'].mean() * 0.3 +      # 0-30 puntos
                segment['barreras_entrada'].mean() * 3 +          # 0-30 puntos
                segment['competencia_intensidad'].mean() * 3 +    # 0-30 puntos
                (10 - segment['regulacion_favorable'].mean()) * 1 # 0-9 puntos
            )
            riesgo_score = min(riesgo_score, 100)
            
            # Score neto
            neto_score = potencial_score - (riesgo_score * 0.5)
            
            # Prioridad
            if neto_score > 60:
                prioridad = 'alta'
            elif neto_score > 40:
                prioridad = 'media'
            else:
                prioridad = 'baja'
            
            scored_opportunities.append({
                **trend,
                'score_potencial': round(potencial_score, 2),
                'score_riesgo': round(riesgo_score, 2),
                'score_neto': round(neto_score, 2),
                'prioridad': prioridad,
                'inversion_requerida': round(segment['inversion_requerida'].mean(), 2),
                'tamano_mercado': round(segment['tamano_mercado'].mean(), 2)
            })
        
        self.opportunities = scored_opportunities
        return scored_opportunities
    
    def segment_by_industry_geography(self):
        """Segmentación por industria y geografía"""
        segmentation = []
        
        for industria in self.market_data['industria'].unique():
            for geografia in self.market_data['geografia'].unique():
                segment = self.market_data[
                    (self.market_data['industria'] == industria) & 
                    (self.market_data['geografia'] == geografia)
                ].tail(3)
                
                opps_in_segment = [o for o in self.opportunities 
                                   if o['industria'] == industria and o['geografia'] == geografia]
                
                segmentation.append({
                    'industria': industria,
                    'geografia': geografia,
                    'oportunidades_count': len(opps_in_segment),
                    'score_promedio': round(np.mean([o['score_neto'] for o in opps_in_segment]), 2) if opps_in_segment else 0,
                    'crecimiento_promedio': round(segment['crecimiento_demanda'].mean(), 2),
                    'tamano_mercado': round(segment['tamano_mercado'].mean(), 2),
                    'roi_promedio': round(segment['roi_potencial'].mean(), 2),
                    'madurez_mercado': 'emergente' if segment['saturacion_mercado'].mean() < 40 else 'maduro' if segment['saturacion_mercado'].mean() < 70 else 'saturado'
                })
        
        return segmentation
    
    def generate_proactive_notifications(self):
        """Genera notificaciones proactivas de oportunidades"""
        notifications = []
        
        for opp in self.opportunities:
            if opp['prioridad'] == 'alta':
                notifications.append({
                    'tipo': 'oportunidad_alta_prioridad',
                    'titulo': f"Oportunidad Alta: {opp['industria']} en {opp['geografia']}",
                    'mensaje': f"Score neto: {opp['score_neto']}. Crecimiento demanda: {opp['crecimiento_demanda']}%",
                    'nivel': 'urgente',
                    'fecha': datetime.now().strftime('%Y-%m-%d %H:%M'),
                    'accion_recomendada': 'Evaluar inversión inmediata'
                })
            
            if opp['tipo_tendencia'] == 'digitalización' and opp['tendencia_digital'] > 25:
                notifications.append({
                    'tipo': 'tendencia_digital',
                    'titulo': f"Tendencia Digital Emergente en {opp['industria']}",
                    'mensaje': f"Digitalización creciendo {opp['tendencia_digital']}%",
                    'nivel': 'importante',
                    'fecha': datetime.now().strftime('%Y-%m-%d %H:%M'),
                    'accion_recomendada': 'Desarrollar estrategia digital'
                })
            
            if opp['score_potencial'] > 70 and opp['score_riesgo'] < 40:
                notifications.append({
                    'tipo': 'oportunidad_optima',
                    'titulo': f"Oportunidad Óptima Detectada",
                    'mensaje': f"{opp['industria']} - {opp['geografia']}: Alto potencial, bajo riesgo",
                    'nivel': 'urgente',
                    'fecha': datetime.now().strftime('%Y-%m-%d %H:%M'),
                    'accion_recomendada': 'Priorizar en pipeline'
                })
        
        self.notifications = notifications
        return notifications
    
    def get_pipeline_dashboard(self):
        """Obtiene datos para dashboard de pipeline de oportunidades"""
        pipeline = {
            'total_oportunidades': len(self.opportunities),
            'por_prioridad': {
                'alta': len([o for o in self.opportunities if o['prioridad'] == 'alta']),
                'media': len([o for o in self.opportunities if o['prioridad'] == 'media']),
                'baja': len([o for o in self.opportunities if o['prioridad'] == 'baja'])
            },
            'top_5_opportunities': sorted(self.opportunities, key=lambda x: x['score_neto'], reverse=True)[:5],
            'por_industria': self._group_by_industry(),
            'por_geografia': self._group_by_geography(),
            'notificaciones_activas': len(self.notifications),
            'fecha_actualizacion': datetime.now().strftime('%Y-%m-%d %H:%M')
        }
        return pipeline
    
    def _group_by_industry(self):
        """Agrupa oportunidades por industria"""
        by_industry = {}
        for industria in self.market_data['industria'].unique():
            opps = [o for o in self.opportunities if o['industria'] == industria]
            by_industry[industria] = {
                'count': len(opps),
                'score_promedio': round(np.mean([o['score_neto'] for o in opps]), 2) if opps else 0
            }
        return by_industry
    
    def _group_by_geography(self):
        """Agrupa oportunidades por geografía"""
        by_geog = {}
        for geog in self.market_data['geografia'].unique():
            opps = [o for o in self.opportunities if o['geografia'] == geog]
            by_geog[geog] = {
                'count': len(opps),
                'score_promedio': round(np.mean([o['score_neto'] for o in opps]), 2) if opps else 0
            }
        return by_geo
    
    def export_pipeline_report(self, format='json'):
        """Exporta reporte del pipeline"""
        report = {
            'fecha_generacion': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'resumen': self.get_pipeline_dashboard(),
            'oportunidades_detalladas': self.opportunities,
            'segmentacion': self.segment_by_industry_geography(),
            'notificaciones': self.notifications,
            'recomendaciones_estrategicas': self._generate_strategic_recommendations()
        }
        
        if format == 'json':
            return json.dumps(report, indent=2, default=str)
        return report
    
    def _generate_strategic_recommendations(self):
        """Genera recomendaciones estratégicas"""
        recommendations = []
        
        # Top oportunidad
        if self.opportunities:
            top = max(self.opportunities, key=lambda x: x['score_neto'])
            recommendations.append({
                'prioridad': 'maxima',
                'tipo': 'inversion',
                'recomendacion': f"Priorizar inversión en {top['industria']} - {top['geografia']} (score: {top['score_neto']})"
            })
        
        # Industrias con más oportunidades
        by_industry = self._group_by_industry()
        top_industry = max(by_industry.items(), key=lambda x: x[1]['count'])[0]
        recommendations.append({
            'prioridad': 'alta',
            'tipo': 'enfoque',
            'recomendacion': f"Concentrar recursos en industria {top_industry}"
        })
        
        # Notificaciones urgentes
        urgent_notifications = [n for n in self.notifications if n['nivel'] == 'urgente']
        if len(urgent_notifications) >= 2:
            recommendations.append({
                'prioridad': 'urgente',
                'tipo': 'accion_inmediata',
                'recomendacion': f"Activar {len(urgent_notifications)} oportunidades urgentes detectadas"
            })
        
        return recommendations


def create_opportunity_dashboard():
    """Crea el layout del dashboard de oportunidades"""
    detector = OpportunityDetector()
    detector.score_opportunities()
    detector.generate_proactive_notifications()
    
    from dash import html, dcc
    
    layout = html.Div([
        # Header
        html.Div([
            html.H1("Detección de Oportunidades - Mercado", 
                    style={'textAlign': 'center', 'color': '#2c3e50', 'margin': '20px'}),
            html.P("Issue #3: MVP - Identificación de Mercado", 
                   style={'textAlign': 'center', 'color': '#7f8c8d'})
        ], style={'backgroundColor': '#ecf0f1', 'padding': '20px'}),
        
        # KPIs
        html.Div([
            html.Div([
                html.H3("Total Oportunidades", style={'color': '#7f8c8d'}),
                html.H2(id='kpi-total-opps', style={'color': '#2c3e50'})
            ], style={'width': '22%', 'display': 'inline-block', 'padding': '20px', 
                      'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                      'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'}),
            
            html.Div([
                html.H3("Prioridad Alta", style={'color': '#7f8c8d'}),
                html.H2(id='kpi-high-priority', style={'color': '#e74c3c'})
            ], style={'width': '22%', 'display': 'inline-block', 'padding': '20px', 
                      'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                      'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'}),
            
            html.Div([
                html.H3("Score Promedio", style={'color': '#7f8c8d'}),
                html.H2(id='kpi-avg-score', style={'color': '#3498db'})
            ], style={'width': '22%', 'display': 'inline-block', 'padding': '20px', 
                      'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                      'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'}),
            
            html.Div([
                html.H3("Notificaciones", style={'color': '#7f8c8d'}),
                html.H2(id='kpi-notifications', style={'color': '#f39c12'})
            ], style={'width': '22%', 'display': 'inline-block', 'padding': '20px', 
                      'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                      'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
        ]),
        
        # Filtros y acciones
        html.Div([
            html.Div([
                html.Label("Industria:"),
                dcc.Dropdown(
                    id='industry-filter',
                    options=[{'label': i, 'value': i} for i in detector.market_data['industria'].unique()],
                    value=None,
                    placeholder='Todas las industrias',
                    clearable=True
                )
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px'}),
            
            html.Div([
                html.Label("Geografía:"),
                dcc.Dropdown(
                    id='geo-filter',
                    options=[{'label': g, 'value': g} for g in detector.market_data['geografia'].unique()],
                    value=None,
                    placeholder='Todas las geografías',
                    clearable=True
                )
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px'}),
            
            html.Div([
                html.Button("Ver Notificaciones", id='notif-btn', n_clicks=0,
                           style={'backgroundColor': '#f39c12', 'color': 'white', 
                                  'padding': '10px 20px', 'border': 'none', 'cursor': 'pointer'})
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px', 'textAlign': 'center'}),
            
            html.Div([
                html.Button("Exportar Pipeline", id='export-pipeline-btn', n_clicks=0,
                           style={'backgroundColor': '#9b59b6', 'color': 'white', 
                                  'padding': '10px 20px', 'border': 'none', 'cursor': 'pointer'})
            ], style={'width': '30%', 'display': 'inline-block', 'margin': '10px', 'textAlign': 'center'})
        ], style={'padding': '20px', 'backgroundColor': '#ffffff', 'margin': '20px', 'borderRadius': '5px'}),
        
        # Top oportunidades
        html.Div([
            html.H2("Top 5 Oportunidades", style={'color': '#2c3e50', 'margin': '20px'}),
            html.Div(id='top-opportunities', style={'padding': '20px'})
        ]),
        
        # Gráficos
        html.Div([
            html.Div([
                dcc.Graph(id='industry-bar')
            ], style={'width': '50%', 'display': 'inline-block'}),
            
            html.Div([
                dcc.Graph(id='geo-bar')
            ], style={'width': '50%', 'display': 'inline-block'})
        ]),
        
        html.Div([
            dcc.Graph(id='priority-pie')
        ]),
        
        # Notificaciones
        html.Div(id='notifications-section', style={'padding': '20px', 'display': 'none', 'backgroundColor': '#fff3cd'}),
        
        # Descarga
        dcc.Download(id='download-pipeline')
    ])
    
    return layout, detector


def register_callbacks(app, detector):
    """Registra callbacks para dashboard de oportunidades"""
    from dash import Input, Output, State
    import plotly.express as px
    
    @app.callback(
        [Output('kpi-total-opps', 'children'),
         Output('kpi-high-priority', 'children'),
         Output('kpi-avg-score', 'children'),
         Output('kpi-notifications', 'children')],
        [Input('industry-filter', 'value'),
         Input('geo-filter', 'value')]
    )
    def update_kpis(industry, geo):
        """Actualiza KPIs del dashboard"""
        opps = detector.opportunities
        if industry:
            opps = [o for o in opps if o['industria'] == industry]
        if geo:
            opps = [o for o in opps if o['geografia'] == geo]
        
        total = len(opps)
        high = len([o for o in opps if o['prioridad'] == 'alta'])
        avg_score = round(np.mean([o['score_neto'] for o in opps]), 1) if opps else 0
        notifs = len(detector.notifications)
        
        return total, high, avg_score, notifs
    
    @app.callback(
        Output('top-opportunities', 'children'),
        [Input('industry-filter', 'value'),
         Input('geo-filter', 'value')]
    )
    def update_top_opportunities(industry, geo):
        """Muestra top oportunidades"""
        opps = detector.opportunities
        if industry:
            opps = [o for o in opps if o['industria'] == industry]
        if geo:
            opps = [o for o in opps if o['geografia'] == geo]
        
        top_5 = sorted(opps, key=lambda x: x['score_neto'], reverse=True)[:5]
        
        cards = []
        for i, opp in enumerate(top_5):
            color = '#e74c3c' if opp['prioridad'] == 'alta' else '#f39c12' if opp['prioridad'] == 'media' else '#27ae60'
            cards.append(
                html.Div([
                    html.H4(f"#{i+1} - {opp['industria']} en {opp['geografia']}", style={'color': color}),
                    html.P(f"Tipo: {opp['tipo_tendencia']}"),
                    html.P(f"Score Neto: {opp['score_neto']} (Potencial: {opp['score_potencial']}, Riesgo: {opp['score_riesgo']})"),
                    html.P(f"Crecimiento Demanda: {opp['crecimiento_demanda']}%"),
                    html.P(f"Inversión Requerida: €{opp['inversion_requerida']:,.0f}"),
                    html.P(f"Prioridad: {opp['prioridad'].upper()}", style={'fontWeight': 'bold'})
                ], style={'width': '18%', 'display': 'inline-block', 'padding': '15px', 
                          'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                          'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)',
                          'borderLeft': f'4px solid {color}', 'verticalAlign': 'top'})
            )
        
        return cards if cards else html.P("No hay oportunidades con los filtros seleccionados")
    
    @app.callback(
        Output('industry-bar', 'figure'),
        [Input('industry-filter', 'value')]
    )
    def update_industry_bar(industry):
        """Gráfico de barras por industria"""
        by_industry = detector._group_by_industry()
        df = pd.DataFrame([{'industria': k, 'count': v['count'], 'score': v['score_promedio']} 
                          for k, v in by_industry.items()])
        
        fig = px.bar(df, x='industria', y='count', color='score',
                     title='Oportunidades por Industria',
                     labels={'count': 'Cantidad', 'industria': 'Industria', 'score': 'Score Promedio'},
                     color_continuous_scale='RdYlGn')
        fig.update_layout(template='plotly_white', height=400)
        return fig
    
    @app.callback(
        Output('geo-bar', 'figure'),
        [Input('geo-filter', 'value')]
    )
    def update_geo_bar(geo):
        """Gráfico de barras por geografía"""
        by_geog = detector._group_by_geography()
        df = pd.DataFrame([{'geografia': k, 'count': v['count'], 'score': v['score_promedio']} 
                          for k, v in by_geog.items()])
        
        fig = px.bar(df, x='geografia', y='count', color='score',
                     title='Oportunidades por Geografía',
                     labels={'count': 'Cantidad', 'geografia': 'Geografía', 'score': 'Score Promedio'},
                     color_continuous_scale='RdYlGn')
        fig.update_layout(template='plotly_white', height=400)
        return fig
    
    @app.callback(
        Output('priority-pie', 'figure'),
        [Input('industry-filter', 'value'),
         Input('geo-filter', 'value')]
    )
    def update_priority_pie(industry, geo):
        """Gráfico de torta por prioridad"""
        opps = detector.opportunities
        if industry:
            opps = [o for o in opps if o['industria'] == industry]
        if geo:
            opps = [o for o in opps if o['geografia'] == geo]
        
        priority_counts = {
            'Alta': len([o for o in opps if o['prioridad'] == 'alta']),
            'Media': len([o for o in opps if o['prioridad'] == 'media']),
            'Baja': len([o for o in opps if o['prioridad'] == 'baja'])
        }
        df = pd.DataFrame([{'prioridad': k, 'count': v} for k, v in priority_counts.items()])
        
        fig = px.pie(df, values='count', names='prioridad', 
                     title='Distribución por Prioridad',
                     color_discrete_sequence=['#e74c3c', '#f39c12', '#27ae60'])
        fig.update_layout(template='plotly_white', height=400)
        return fig
    
    @app.callback(
        Output('notifications-section', 'children'),
        Output('notifications-section', 'style'),
        [Input('notif-btn', 'n_clicks')]
    )
    def show_notifications(n_clicks):
        """Muestra notificaciones proactivas"""
        if n_clicks and n_clicks % 2 == 1:
            notifs = detector.notifications
            
            notif_cards = []
            for notif in notifs:
                color = '#e74c3c' if notif['nivel'] == 'urgente' else '#f39c12'
                notif_cards.append(
                    html.Div([
                        html.H4(f"🔔 {notif['titulo']}", style={'color': color}),
                        html.P(notif['mensaje']),
                        html.P(f"Nivel: {notif['nivel'].upper()}", style={'fontWeight': 'bold'}),
                        html.P(f"Acción: {notif['accion_recomendada']}"),
                        html.P(f"Fecha: {notif['fecha']}")
                    ], style={'width': '30%', 'display': 'inline-block', 'padding': '15px', 
                              'margin': '10px', 'backgroundColor': '#ffffff', 'borderRadius': '5px',
                              'textAlign': 'center', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)',
                              'borderLeft': f'4px solid {color}'})
                )
            
            if not notif_cards:
                notif_cards = [html.P("No hay notificaciones activas", style={'textAlign': 'center'})]
            
            return html.Div(notif_cards), {'display': 'block', 'padding': '20px'}
        else:
            return None, {'display': 'none'}
    
    @app.callback(
        Output('download-pipeline', 'data'),
        [Input('export-pipeline-btn', 'n_clicks')]
    )
    def export_pipeline(n_clicks):
        """Exporta pipeline de oportunidades"""
        if n_clicks and n_clicks % 2 == 1:
            report_json = detector.export_pipeline_report(format='json')
            return dict(content=report_json, filename='pipeline_oportunidades.json')
        return None
    
    return None


if __name__ == '__main__':
    print("Módulo de Detección de Oportunidades - Issue #3")
    detector = OpportunityDetector()
    print(f"Industrias analizadas: {len(detector.market_data['industria'].unique())}")
    print(f"Geografías: {len(detector.market_data['geografia'].unique())}")
    
    trends = detector.detect_trends()
    print(f"Tendencias detectadas: {len(trends)}")
    
    opps = detector.score_opportunities()
    print(f"Oportunidades scored: {len(opps)}")
    
    notifs = detector.generate_proactive_notifications()
    print(f"Notificaciones generadas: {len(notifs)}")
    
    pipeline = detector.get_pipeline_dashboard()
    print(f"Pipeline total: {pipeline['total_oportunidades']} oportunidades")
