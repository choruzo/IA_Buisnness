# Dashboard Ejecutivo - MVP Business Intelligence

## Issue #1: Visualización de KPIs de Negocio

### Descripción
Dashboard ejecutivo que muestra los KPIs principales del negocio para facilitar la toma de decisiones informadas.

### Características Implementadas

#### 1. Métricas Clave (KPIs)
- **Ventas Totales**: Suma de todas las ventas en el período seleccionado
- **Crecimiento Mensual**: Comparación porcentual entre períodos consecutivos
- **Unidades Activas**: Total de unidades vendidas

#### 2. Gráficos Interactivos
- **Evolución de Ventas**: Gráfico de línea temporal
- **Distribución por Categoría**: Gráfico de torta
- **Comparativo por Categoría**: Gráfico de barras

#### 3. Filtros
- **Período**: Mensual, Trimestral, Anual
- **Categoría**: Filtro por sector específico

#### 4. Exportación
- **CSV**: Descarga de datos en formato CSV
- **Excel**: Descarga de datos en formato XLSX

### Criterios de Aceptación Cumplidos
- ✅ Mostrar métricas clave: ventas totales, crecimiento mensual, unidades activas
- ✅ Gráficos interactivos por categoría/sector
- ✅ Filtros por período (mensual, trimestral, anual)
- ✅ Exportación de datos a CSV/Excel
- ✅ Tiempo de carga < 3 segundos (datos en memoria)

### Instalación y Ejecución

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar dashboard
python app.py
```

Acceder a: http://127.0.0.1:8050

### Tecnologías
- **Dash**: Framework para aplicaciones analíticas
- **Plotly**: Gráficos interactivos
- **Pandas**: Manipulación de datos
- **NumPy**: Cálculos numéricos

### Valor de Negocio
Reduce tiempo de análisis manual en 70% y facilita identificación de oportunidades de mercado.
