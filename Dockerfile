# ============================================
# Docker Image para Fisica y Simulaciones
# ============================================

FROM python:3.11-bookworm

LABEL maintainer="Physics Simulation Environment"

# Variables de entorno
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Directorio de trabajo
WORKDIR /workspace

# Actualizar repositorios
RUN apt-get update

# Dependencias de compilacion
RUN apt-get install -y \
    build-essential \
    gcc \
    g++ \
    gfortran

# Dependencias de Manim
RUN apt-get install -y \
    libcairo2-dev \
    libpango1.0-dev \
    ffmpeg

# LaTeX (version minima para formulas)
RUN apt-get install -y \
    texlive-latex-base \
    texlive-latex-recommended \
    dvipng \
    cm-super

# Herramientas adicionales
RUN apt-get install -y \
    git \
    curl \
    wget

# Librerias para graficos
RUN apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    pkg-config

# Limpiar cache
RUN apt-get clean && rm -rf /var/lib/apt/lists/*

# Actualizar pip
RUN pip install --upgrade pip setuptools wheel

# ============================================
# LIBRERIAS PYTHON
# ============================================

# Manim
RUN pip install --no-cache-dir manim

# Librerias cientificas
RUN pip install --no-cache-dir \
    numpy \
    scipy \
    matplotlib \
    pandas \
    sympy

# Visualizacion
RUN pip install --no-cache-dir \
    plotly \
    bokeh

# Fisica
RUN pip install --no-cache-dir \
    pint \
    uncertainties

# Jupyter
RUN pip install --no-cache-dir \
    jupyter \
    jupyterlab \
    notebook \
    ipywidgets

# Herramientas adicionales
RUN pip install --no-cache-dir \
    tqdm \
    pillow \
    imageio

# Crear directorios
RUN mkdir -p /workspace/projects /workspace/media /workspace/data

# Exponer puerto Jupyter
EXPOSE 8888

# Comando por defecto
CMD ["/bin/bash"]
