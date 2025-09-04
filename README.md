# Volcanic Forecasting Library

Una biblioteca de Python para el análisis estadístico y pronóstico de erupciones volcánicas basada en métodos de distribución de probabilidad y análisis de series temporales.

## Descripción

Esta biblioteca implementa metodologías estadísticas para el análisis de patrones temporales en actividad volcánica, comenzando con la replicación y extensión del trabajo pionero del Dr. Hugo Delgado sobre el análisis del volcán Popocatépetl. La biblioteca proporciona herramientas para el análisis de períodos de reposo entre erupciones y la estimación de probabilidades de actividad futura utilizando distribuciones estadísticas apropiadas.

### Metodología Base

El proyecto se fundamenta en el análisis histórico de erupciones del volcán Popocatépetl (1347-1927) utilizando distribución exponencial con estimación por máxima verosimilitud (MLE). La metodología replica exactamente los criterios de exclusión del Dr. Hugo Delgado, analizando 21 períodos de reposo después de excluir las primeras tres fechas por incertidumbre histórica y la erupción de 1919-1927 por ser artificialmente producida.

### Enfoques Futuros Planificados

La biblioteca se expandirá progresivamente para incluir modelos estadísticos más sofisticados inspirados en trabajos recientes como el análisis de clusters temporales del volcán Galeras (Sandri et al., 2021), análisis de supervivencia con distribuciones Weibull y Brownian Passage Time, modelos autoregresivos para series temporales volcánicas, y algoritmos de machine learning para identificación de patrones multidimensionales.

## Características Actuales

- Cálculo de períodos de reposo entre erupciones consecutivas
- Estimación por máxima verosimilitud para distribución exponencial
- Cálculo de estadísticas descriptivas comprehensivas
- Análisis de función de distribución acumulada (CDF)
- Cálculo de percentiles y probabilidades predictivas
- Visualizaciones estadísticas especializadas para datos volcánicos
- Validación contra resultados del trabajo original del Dr. Hugo Delgado

## Instalación

### Requisitos del Sistema

- Python 3.8 o superior
- Conda o Miniconda instalado

### Configuración del Entorno

```bash
# Clonar el repositorio
git clone https://github.com/gonorandres/volcanic-forecasting.git
cd volcanic-forecasting

# Crear entorno conda
conda env create -f environment.yml
conda activate volcanic-forecasting

# Instalación en modo desarrollo
pip install -e .
```

## Uso Básico

```python
from volcanic_forecasting.models import ExponentialAnalysis
from volcanic_forecasting.data import load_popocatepetl_data

# Cargar datos históricos del Popocatépetl
eruptions = load_popocatepetl_data()

# Crear instancia de análisis exponencial
analysis = ExponentialAnalysis()

# Calcular períodos de reposo
repose_periods = analysis.calculate_repose_periods(eruptions)

# Ajustar distribución exponencial
mle_results = analysis.fit_exponential(repose_periods)

# Calcular probabilidades predictivas
probability_1_year = analysis.calculate_eruption_probability(1)
probability_10_years = analysis.calculate_eruption_probability(10)

print(f"Probabilidad de erupción en 1 año: {probability_1_year:.3f}")
print(f"Probabilidad de erupción en 10 años: {probability_10_years:.3f}")
```

## Estructura del Proyecto

```
volcanic_forecasting/
├── data/              # Módulos de carga y procesamiento de datos
├── models/            # Modelos estadísticos y algoritmos
├── visualization/     # Generación de gráficos y visualizaciones
├── utils/             # Funciones de utilidad y helpers
notebooks/             # Análisis exploratorios y demostraciones
tests/                 # Pruebas unitarias y de integración
docs/                  # Documentación técnica detallada
examples/              # Ejemplos prácticos de uso
```

## Datos de Referencia

La biblioteca incluye datos históricos validados de erupciones volcánicas, comenzando con el registro completo del volcán Popocatépetl desde 1347 hasta 1927. Los datos han sido procesados siguiendo exactamente los criterios metodológicos establecidos por el Dr. Hugo Delgado, asegurando la reproducibilidad de resultados científicos.

## Validación Científica

Los resultados de la implementación han sido validados contra los valores reportados en el trabajo original del Dr. Hugo Delgado, con coincidencia en parámetros clave como media de períodos de reposo (17 años), desviación estándar (19.05 años), y número de períodos analizados (21 períodos).

## Contribuciones

Las contribuciones son bienvenidas, especialmente en las siguientes áreas: implementación de nuevos modelos estadísticos para análisis volcánico, extensión de datasets con registros de otros volcanes, mejoras en algoritmos de visualización, y desarrollo de pruebas unitarias adicionales.

## Referencias Académicas

- Delgado, G.H., Carrasco, N.G., Urrutia, F.J., and Casanova, B.J.M. "Analysis of the Eruptive Records of the Popocatepetl Volcano, Mexico"
- Sandri, L., Garcia, A., Costa, A., Guerrero Lopez, A., & Cordoba, G. (2021). "Stochastic Modeling of Explosive Eruptive Events at Galeras Volcano, Colombia." Frontiers in Earth Science, 8, 583703.
- Thorlaksson, J.E. (1967). "A probability model of volcanoes and the probability of eruptions of Hekla and Katla." Bull.Vol., 31, 97-106.

## Licencia

Este proyecto se distribuye bajo licencia MIT. Consulte el archivo LICENSE para detalles completos.

## Contacto y Soporte

Para preguntas técnicas, reportes de errores, o sugerencias de mejora, utilice el sistema de issues de GitHub del repositorio del proyecto.