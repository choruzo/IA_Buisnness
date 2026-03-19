# Detección de Oportunidades - MVP Business Intelligence

## Issue #3: Identificación de Mercado

### Descripción
Identificación automática de oportunidades de mercado emergentes para capitalizarlas antes que la competencia.

### Características Implementadas

#### 1. Algoritmo de Detección de Tendencias Emergentes
- **Detección multi-señal**: Crecimiento de demanda, tendencia digital, ROI emergente
- **Clasificación de tendencias**: Digitalización, crecimiento demanda, rentabilidad emergente, oportunidad mixta
- **Cálculo de confiabilidad**: Basado en volatilidad y consistencia de datos
- **Ventana temporal**: Análisis de últimos 3 meses vs período anterior

#### 2. Scoring de Oportunidades por Potencial/Riesgo
- **Score de Potencial (0-100)**:
  - Crecimiento demanda (hasta 45 puntos)
  - Tendencia digital (hasta 30 puntos)
  - ROI trend (hasta 22.5 puntos)
- **Score de Riesgo (0-100)**:
  - Saturación mercado
  - Barreras de entrada
  - Intensidad competitiva
  - Regulación favorable
- **Score Neto**: Potencial - (Riesgo × 0.5)
- **Priorización**: Alta (>60), Media (40-60), Baja (<40)

#### 3. Segmentación por Industria/Geografía
- **6 Industrias**: Tecnología, Salud, Finanzas, Retail, Manufactura, Energía
- **6 Geografías**: España, México, Colombia, Argentina, Chile, Perú
- **Madurez de mercado**: Emergente, Maduro, Saturado
- **Métricas por segmento**: Count, score promedio, crecimiento, tamaño mercado, ROI

#### 4. Notificaciones Proactivas
- **Oportunidad alta prioridad**: Score neto >60 con crecimiento significativo
- **Tendencia digital**: Digitalización creciendo >25%
- **Oportunidad óptima**: Alto potencial (>70) con bajo riesgo (<40)
- **Niveles**: Urgente, Importante
- **Acción recomendada**: Incluida en cada notificación

#### 5. Dashboard de Pipeline de Oportunidades
- **KPIs**: Total oportunidades, prioridad alta, score promedio, notificaciones
- **Top 5 oportunidades**: Cards detalladas con scoring completo
- **Visualizaciones**:
  - Barras por industria (con score promedio)
  - Barras por geografía (con score promedio)
  - Torta por prioridad
- **Filtros**: Industria y geografía
- **Exportación**: Pipeline completo en JSON

### Criterios de Aceptación Cumplidos
- ✅ Algoritmo detección tendencias
- ✅ Scoring oportunidades por potencial/riesgo
- ✅ Segmentación por industria/geografía
- ✅ Notificaciones proactivas de oportunidades
- ✅ Dashboard de pipeline de oportunidades

### Instalación y Ejecución

```bash
# Instalar dependencias (incluir scikit-learn)
pip install -r requirements.txt

# Ejecutar dashboard de oportunidades
python app_oportunidades.py
```

Acceder a: http://127.0.0.1:8052

### Módulo Principal
- `opportunity_detection.py`: Clase `OpportunityDetector` con algoritmos de ML

### Tecnologías
- **Dash**: Framework para aplicaciones analíticas
- **Plotly**: Gráficos interactivos
- **Pandas**: Manipulación de datos
- **NumPy**: Cálculos numéricos
- **Scikit-learn**: StandardScaler para normalización
- **JSON**: Exportación de reportes

### Valor de Negocio
Facilita identificación de oportunidades de mercado y reduce tiempo de análisis manual en 70% mediante:
- Detección temprana de tendencias emergentes
- Priorización basada en scoring objetivo
- Segmentación estratégica por industria/geografía
- Notificaciones proactivas para acción inmediata

### Integración con Issues #1 y #2
Los tres módulos forman una plataforma BI completa:
- Issue #1: Dashboard Ejecutivo (KPIs internos)
- Issue #2: Análisis de Competencia (benchmarking externo)
- Issue #3: Detección de Oportunidades (prospección de mercado)