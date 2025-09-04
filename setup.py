#!/usr/bin/env python3
"""
Setup configuration for Volcanic Forecasting Library
Biblioteca de análisis estadístico y pronóstico de erupciones volcánicas
"""

from setuptools import setup, find_packages
import os

# Leer descripción larga desde README.md
def read_long_description():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Leer requirements desde archivo
def read_requirements():
    requirements = []
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#") and not line.startswith("-"):
                requirements.append(line)
    return requirements

# Configuración principal del paquete
setup(
    # Información básica del paquete
    name="volcanic-forecasting",
    version="0.1.0",
    
    # Información del autor y mantenimiento
    author="Andre González Ortega",
    author_email="gonorandres@ciencias.unam.mx", 
    
    # Descripción del proyecto
    description="Biblioteca de Python para análisis estadístico y pronóstico de erupciones volcánicas",
    long_description=read_long_description(),
    long_description_content_type="text/markdown",
    
    # URLs del proyecto
    url="https://github.com/gonorandres/volcanic-forecasting",
    project_urls={
        "Bug Tracker": "https://github.com/GonorAndres/volcanic-forecasting/issues",
        "Documentation": "https://github.com/GonorAndres/volcanic-forecasting/docs",
        "Source Code": "https://github.com/GonorAndres/volcanic-forecasting",
    },
    
    # Configuración de paquetes
    packages=find_packages(),
    package_data={
        "volcanic_forecasting": [
            "data/*.json",
            "data/*.csv",
            "data/historical/*",
        ]
    },
    include_package_data=True,
    
    # Dependencias del proyecto
    install_requires=[
        "numpy>=1.21.0",
        "scipy>=1.7.0",
        "pandas>=1.3.0",
        "matplotlib>=3.4.0",
        "seaborn>=0.11.0",
        "plotly>=5.0.0",
        "statsmodels>=0.12.0",
        "jupyter>=1.0.0",
    ],
    
    # Dependencias opcionales por funcionalidad
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
        ],
        "docs": [
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=0.5.0",
        ],
        "advanced": [
            "scikit-learn>=1.0.0",
            "tensorflow>=2.6.0",
        ],
        "geo": [
            "geopandas>=0.9.0",
            "folium>=0.12.0",
        ],
        "all": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=0.5.0",
            "scikit-learn>=1.0.0",
            "geopandas>=0.9.0",
            "folium>=0.12.0",
        ],
    },
    
    # Configuración de compatibilidad
    python_requires=">=3.8",
    
    # Clasificadores para PyPI
    classifiers=[
        # Estado de desarrollo
        "Development Status :: 3 - Alpha",
        
        # Audiencia objetivo
        "Intended Audience :: Science/Research",
        "Intended Audience :: Education",
        
        # Categoría del software
        "Topic :: Scientific/Engineering",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Scientific/Engineering :: Visualization",
        
        # Licencia
        "License :: OSI Approved :: MIT License",
        
        # Compatibilidad con sistemas operativos
        "Operating System :: OS Independent",
        
        # Compatibilidad con versiones de Python
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        
        # Características especiales
        "Natural Language :: Spanish",
        "Natural Language :: English",
    ],
    
    # Palabras clave para búsqueda
    keywords=[
        "volcanes", "volcanoes", "statistical analysis", "forecasting", 
        "exponential distribution", "maximum likelihood", "time series",
        "eruption prediction", "geological statistics", "popocatepetl",
        "volcanic hazards", "probabilistic modeling"
    ],
    
    # Puntos de entrada para herramientas de línea de comandos
    entry_points={
        "console_scripts": [
            "volcanic-analysis=volcanic_forecasting.cli:main",
        ],
    },
    
    # Configuración de archivos de datos
    zip_safe=False,
    
    # Información adicional de licencia
    license="MIT",
    license_files=("LICENSE",),
)

# Información post-instalación
print("\n" + "="*60)
print("VOLCANIC FORECASTING LIBRARY - INSTALACIÓN COMPLETADA")
print("="*60)
print("Biblioteca para análisis estadístico de erupciones volcánicas")
print("Basada en el trabajo del Dr. Hugo Delgado (Volcán Popocatépetl)")
print("\nPara comenzar:")
print("  import volcanic_forecasting")
print("  from volcanic_forecasting.models import ExponentialAnalysis")
print("\nDocumentación: README.md")
print("Ejemplos: ./examples/")
print("Notebooks: ./notebooks/")
print("="*60)