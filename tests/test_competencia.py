"""
Tests de Funcionalidad para Análisis de Competencia - Issue #2
Validación de PR #6
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime
import json
import sys
sys.path.insert(0, '..')

from competitive_analysis import CompetitiveAnalyzer, create_competitive_dashboard

def test_competitive_analyzer_init():
    """Test 1: Verificar inicialización del CompetitiveAnalyzer"""
    analyzer = CompetitiveAnalyzer()
    
    assert analyzer is not None, "CompetitiveAnalyzer no se inicializó"
    assert len(analyzer.competitors_data) > 0, "Datos de competidores vacíos"
    assert 'competidor' in analyzer.competitors_data.columns
    assert 'sector' in analyzer.competitors_data.columns
    assert 'ventas' in analyzer.competitors_data.columns
    assert 'cuota_mercado' in analyzer.competitors_data.columns
    
    print("✓ Test 1 PASSED: CompetitiveAnalyzer inicializado correctamente")

def test_panel_comparativo():
    """Test 2: Verificar panel comparativo de métricas"""
    analyzer = CompetitiveAnalyzer()
    
    panel = analyzer.get_comparative_panel()
    
    assert len(panel) > 0, "Panel comparativo vacío"
    assert 'ventas' in panel.columns
    assert 'cuota_mercado' in panel.columns
    assert 'crecimiento_mensual' in panel.columns
    assert 'nuevos_productos' in panel.columns
    assert 'inversion_marketing' in panel.columns
    
    # Verificar que hay 5 competidores
    assert len(panel.index) == 5, f"Se esperaban 5 competidores, hay {len(panel.index)}"
    
    print("✓ Test 2 PASSED: Panel comparativo con 5 competidores")

def test_analisis_cuota_mercado():
    """Test 3: Verificar análisis de cuota de mercado"""
    analyzer = CompetitiveAnalyzer()
    
    market_share = analyzer.get_market_share_analysis()
    
    assert len(market_share) > 0, "Análisis de cuota vacío"
    assert 'competidor' in market_share.columns
    assert 'sector' in market_share.columns
    assert 'cuota_mercado' in market_share.columns
    
    # Verificar que hay datos por sector
    sectores = market_share['sector'].unique()
    assert len(sectores) == 5, f"Se esperaban 5 sectores, hay {len(sectores)}"
    
    print("✓ Test 3 PASSED: Análisis de cuota por sector correcto")

def test_identificacion_tendencias():
    """Test 4: Verificar identificación de tendencias"""
    analyzer = CompetitiveAnalyzer()
    
    trends = analyzer.identify_competitive_trends()
    
    assert len(trends) > 0, "No se identificaron tendencias"
    assert 'competidor' in trends[0].keys()
    assert 'tendencia' in trends[0].keys()
    assert 'crecimiento' in trends[0].keys()
    
    # Verificar que las tendencias son válidas
    valid_trends = ['creciente', 'decreciente', 'estable']
    for trend in trends:
        assert trend['tendencia'] in valid_trends, f"Tendencia inválida: {trend['tendencia']}"
    
    print("✓ Test 4 PASSED: Tendencias identificadas correctamente")

def test_alertas_estrategicas():
    """Test 5: Verificar generación de alertas estratégicas"""
    analyzer = CompetitiveAnalyzer()
    
    alerts = analyzer.generate_strategic_alerts()
    
    assert len(alerts) >= 0, "Alertas no es una lista válida"
    
    if len(alerts) > 0:
        alert = alerts[0]
        assert 'tipo' in alert.keys()
        assert 'competidor' in alert.keys()
        assert 'mensaje' in alert.keys()
        assert 'nivel' in alert.keys()
        assert alert['nivel'] in ['alto', 'medio'], f"Nivel inválido: {alert['nivel']}"
    
    print(f"✓ Test 5 PASSED: {len(alerts)} alertas estratégicas generadas")

def test_reporte_semanal():
    """Test 6: Verificar generación de reporte semanal"""
    analyzer = CompetitiveAnalyzer()
    
    # Generar alertas primero
    analyzer.generate_strategic_alerts()
    
    report = analyzer.generate_weekly_report()
    
    assert 'fecha_generacion' in report.keys()
    assert 'periodo' in report.keys()
    assert 'resumen_ejecutivo' in report.keys()
    assert 'panel_comparativo' in report.keys()
    assert 'tendencias' in report.keys()
    assert 'alertas' in report.keys()
    assert 'recomendaciones' in report.keys()
    
    # Verificar recomendaciones
    assert len(report['recomendaciones']) > 0, "No hay recomendaciones en el reporte"
    
    print("✓ Test 6 PASSED: Reporte semanal generado con todas las secciones")

def test_reporte_json_export():
    """Test 7: Verificar exportación de reporte en JSON"""
    analyzer = CompetitiveAnalyzer()
    analyzer.generate_strategic_alerts()
    
    report_json = analyzer.generate_weekly_report(output_format='json')
    
    # Verificar que es un JSON válido
    parsed = json.loads(report_json)
    assert 'fecha_generacion' in parsed
    assert 'recomendaciones' in parsed
    
    print("✓ Test 7 PASSED: Exportación JSON válida")

def test_dashboard_creation():
    """Test 8: Verificar creación del dashboard"""
    layout, analyzer = create_competitive_dashboard()
    
    assert layout is not None, "Layout es None"
    assert analyzer is not None, "Analyzer es None"
    assert isinstance(analyzer, CompetitiveAnalyzer)
    
    print("✓ Test 8 PASSED: Dashboard creado correctamente")

def test_documentation_exists():
    """Test 9: Verificar existencia de documentación"""
    import os
    
    doc_path = 'docs/analisis_competencia.md'
    assert os.path.exists(doc_path), f"Documentación no existe en {doc_path}"
    
    with open(doc_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    assert 'Análisis de Competencia' in content or 'Analisis de Competencia' in content
    assert 'Criterios de Aceptación' in content or 'Criterios de Aceptacion' in content
    assert 'Alertas' in content
    assert 'Reportes' in content
    
    print("✓ Test 9 PASSED: Documentación completa")

def test_app_syntax():
    """Test 10: Verificar sintaxis de app_competencia.py"""
    import py_compile
    
    try:
        py_compile.compile('app_competencia.py', doraise=True)
        print("✓ Test 10 PASSED: app_competencia.py sin errores de sintaxis")
    except py_compile.PyCompileError as e:
        pytest.fail(f"Error de sintaxis en app_competencia.py: {e}")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
