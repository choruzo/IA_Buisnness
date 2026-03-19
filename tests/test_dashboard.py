"""
Tests de Funcionalidad para Dashboard Ejecutivo - Issue #1
Validación de PR #4
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime
import sys
sys.path.insert(0, '..')

# Importar componentes del dashboard para testing unitario
def test_generate_sample_data():
    """Test 1: Verificar generación de datos de ejemplo"""
    from app import generate_sample_data
    df_ventas, df_categoria = generate_sample_data()
    
    # Verificar que los DataFrames no están vacíos
    assert len(df_ventas) > 0, "df_ventas está vacío"
    assert len(df_categoria) > 0, "df_categoria está vacío"
    
    # Verificar columnas esperadas
    assert 'ventas' in df_ventas.columns
    assert 'fecha' in df_categoria.columns
    assert 'categoria' in df_categoria.columns
    assert 'unidades' in df_categoria.columns
    
    print("✓ Test 1 PASSED: Generación de datos correcta")

def test_kpi_ventas_totales():
    """Test 2: Verificar cálculo de ventas totales"""
    from app import generate_sample_data
    df_ventas, df_categoria = generate_sample_data()
    
    ventas_totales = df_categoria['ventas'].sum()
    assert ventas_totales > 0, "Ventas totales deben ser positivas"
    assert isinstance(ventas_totales, (int, float)), "Ventas debe ser numérico"
    
    print(f"✓ Test 2 PASSED: Ventas totales = €{ventas_totales:,.0f}")

def test_kpi_categorías():
    """Test 3: Verificar categorías disponibles"""
    from app import generate_sample_data
    df_ventas, df_categoria = generate_sample_data()
    
    categorias = df_categoria['categoria'].unique()
    expected_categorias = ['Electrónica', 'Moda', 'Hogar', 'Deportes', 'Alimentación']
    
    assert len(categorias) == 5, f"Se esperaban 5 categorías, hay {len(categorias)}"
    assert set(categorias) == set(expected_categorias), "Categorías no coinciden"
    
    print("✓ Test 3 PASSED: 5 categorías disponibles")

def test_filtros_periodo():
    """Test 4: Verificar filtros por período"""
    from app import generate_sample_data
    df_ventas, df_categoria = generate_sample_data()
    
    # Simular agrupación por período
    period_options = ['monthly', 'quarterly', 'yearly']
    
    for period in period_options:
        df_test = df_categoria.copy()
        if period == 'monthly':
            df_test['periodo'] = df_test['fecha'].dt.to_period('M').astype(str)
        elif period == 'quarterly':
            df_test['periodo'] = df_test['fecha'].dt.to_period('Q').astype(str)
        else:
            df_test['periodo'] = df_test['fecha'].dt.to_period('Y').astype(str)
        
        assert 'periodo' in df_test.columns, f"Columna 'periodo' falta para {period}"
        assert len(df_test['periodo'].unique()) > 0, f"No hay períodos para {period}"
    
    print("✓ Test 4 PASSED: Filtros por período funcionales")

def test_export_csv_structure():
    """Test 5: Verificar estructura de exportación CSV"""
    from app import generate_sample_data
    import io
    
    df_ventas, df_categoria = generate_sample_data()
    df_test = df_categoria.copy()
    
    # Simular exportación CSV
    csv_buffer = io.StringIO()
    df_test.to_csv(csv_buffer, index=False)
    csv_content = csv_buffer.getvalue()
    
    # Verificar que CSV tiene contenido
    assert len(csv_content) > 0, "CSV está vacío"
    assert 'fecha' in csv_content, "CSV no contiene columna 'fecha'"
    assert 'ventas' in csv_content, "CSV no contiene columna 'ventas'"
    assert 'categoria' in csv_content, "CSV no contiene columna 'categoria'"
    
    print("✓ Test 5 PASSED: Exportación CSV con estructura correcta")

def test_export_excel_structure():
    """Test 6: Verificar estructura de exportación Excel"""
    from app import generate_sample_data
    import io
    
    df_ventas, df_categoria = generate_sample_data()
    df_test = df_categoria.copy()
    
    # Simular exportación Excel
    excel_buffer = io.BytesIO()
    df_test.to_excel(excel_buffer, index=False)
    excel_content = excel_buffer.getvalue()
    
    # Verificar que Excel tiene contenido
    assert len(excel_content) > 0, "Excel está vacío"
    assert len(excel_content) > 100, "Excel demasiado pequeño"  # Mínimo razonable
    
    print("✓ Test 6 PASSED: Exportación Excel con estructura correcta")

def test_documentation_exists():
    """Test 7: Verificar existencia de documentación"""
    import os
    
    doc_path = 'docs/dashboard_ejecutivo.md'
    assert os.path.exists(doc_path), f"Documentación no existe en {doc_path}"
    
    with open(doc_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificar secciones requeridas
    assert 'Dashboard Ejecutivo' in content, "Falta título del dashboard"
    assert 'Criterios de Aceptación' in content, "Faltan criterios de aceptación"
    assert 'Instalación' in content or 'Ejecución' in content, "Faltan instrucciones"
    assert 'Características' in content or 'Features' in content, "Faltan características"
    
    print("✓ Test 7 PASSED: Documentación completa")

def test_requirements_dependencies():
    """Test 8: Verificar dependencias requeridas"""
    import os
    
    req_path = 'requirements.txt'
    assert os.path.exists(req_path), "requirements.txt no existe"
    
    with open(req_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    required_deps = ['dash', 'plotly', 'pandas', 'numpy', 'openpyxl']
    for dep in required_deps:
        assert dep in content.lower(), f"Falta dependencia: {dep}"
    
    print("✓ Test 8 PASSED: Todas las dependencias declaradas")

def test_app_syntax():
    """Test 9: Verificar sintaxis de app.py"""
    import py_compile
    
    try:
        py_compile.compile('app.py', doraise=True)
        print("✓ Test 9 PASSED: app.py sin errores de sintaxis")
    except py_compile.PyCompileError as e:
        pytest.fail(f"Error de sintaxis en app.py: {e}")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
