# Análisis de Competencia - MVP Business Intelligence

## Issue #2: Benchmarking de Mercado

### Descripción
Herramientas para comparar nuestro desempeño con la competencia e identificar ventajas competitivas.

### Características Implementadas

#### 1. Panel Comparativo de Métricas
- Comparación de ventas totales vs competidores
- Cuota de mercado por competidor
- Crecimiento mensual promedio
- Nuevos productos lanzados
- Inversión en marketing

#### 2. Análisis de Cuota de Mercado
- Gráfico de torta: distribución por competidor
- Gráfico de barras agrupadas: cuota por sector
- Filtros por industria específica

#### 3. Identificación de Tendencias Competitivas
- Detección de tendencias (creciente/decreciente/estable)
- Cálculo de crecimiento porcentual
- Análisis de evolución temporal de ventas

#### 4. Alertas de Movimientos Estratégicos
- **Crecimiento agresivo**: Detecta competidores con crecimiento >15%
- **Lanzamiento de productos**: Alerta por lanzamientos masivos (≥15 productos)
- **Ventaja competitiva**: Notifica cuando competidor supera nuestra cuota en 20%
- Niveles de alerta: alto, medio

#### 5. Reportes Automatizados Semanales
- Resumen ejecutivo con métricas clave
- Panel comparativo completo
- Tendencias identificadas
- Alertas activas
- Recomendaciones estratégicas
- Exportación en formato JSON

### Criterios de Aceptación Cumplidos
- ✅ Panel comparativo de métricas vs competencia
- ✅ Análisis de cuota de mercado por sector
- ✅ Identificación de tendencias competitivas
- ✅ Alertas de movimientos estratégicos de competidores
- ✅ Reportes automatizados semanales

### Instalación y Ejecución

```bash
# Instalar dependencias (ya instaladas para Issue #1)
pip install -r requirements.txt

# Ejecutar dashboard de competencia
python app_competencia.py
```

Acceder a: http://127.0.0.1:8051

### Módulo Principal
- `competitive_analysis.py`: Clase `CompetitiveAnalyzer` con toda la lógica de análisis

### Tecnologías
- **Dash**: Framework para aplicaciones analíticas
- **Plotly**: Gráficos interactivos
- **Pandas**: Manipulación y análisis de datos
- **NumPy**: Cálculos numéricos
- **JSON**: Exportación de reportes

### Valor de Negocio
Permite ajustar estrategia competitiva y mantener ventaja en el mercado mediante:
- Detección temprana de amenazas competitivas
- Identificación de oportunidades de diferenciación
- Optimización de recursos basada en benchmarking

### Integración con Issue #1
El módulo `competitive_analysis.py` puede integrarse con el dashboard ejecutivo para una visión completa del negocio.
