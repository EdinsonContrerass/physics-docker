# 🔬 Physics Simulation Lab

Entorno Docker completo para **simulaciones de física**, **animaciones matemáticas** con Manim y **difusión científica**.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Características

- 🎬 **Manim** - Animaciones matemáticas estilo 3Blue1Brown
- 📓 **Jupyter Lab** - Notebooks interactivos
- 🧮 **NumPy, SciPy, SymPy** - Cálculo científico
- 📊 **Matplotlib, Plotly, Bokeh** - Visualización
- ⚛️ **Pint, uncertainties** - Unidades físicas y propagación de errores
- 📐 **LaTeX** - Fórmulas matemáticas de calidad

## 📦 Contenido

```
physics-docker/
├── Dockerfile              # Imagen Docker
├── docker-compose.yml      # Orquestación
├── run.bat                 # Menú Windows (CMD)
├── run.ps1                 # Menú Windows (PowerShell)
├── projects/
│   ├── 01_mecanica_clasica.ipynb    # Proyectiles, péndulos, colisiones
│   ├── 02_electromagnetismo.ipynb   # Campos, circuitos RLC
│   ├── 03_ondas_optica.ipynb        # Ondas, interferencia, difracción
│   ├── ejemplo_manim.py             # Animaciones de física
│   ├── ejemplo_simulacion.py        # Simulaciones numéricas
│   └── menu.py                      # Menú interactivo interno
├── media/                  # Videos e imágenes generados
└── data/                   # Datos de entrada
```

## 🚀 Inicio Rápido

### Requisitos

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Windows 10/11 (o adaptar scripts para Linux/Mac)

### Instalación

```bash
# Clonar repositorio
git clone https://github.com/TU_USUARIO/physics-docker.git
cd physics-docker

# Construir imagen (10-20 min primera vez)
docker-compose build
```

### Uso

**Opción 1: Menú gráfico (Windows)**

```bash
# Doble clic en run.bat
# O ejecutar en PowerShell:
.\run.ps1
```

**Opción 2: Comandos directos**

```bash
# Terminal interactiva con menú
docker-compose run --rm physics-lab python /workspace/projects/menu.py

# Jupyter Lab
docker-compose up jupyter
# Abrir: http://localhost:8888/lab?token=physics2024

# Ejecutar script
docker-compose run --rm physics-lab python /workspace/projects/ejemplo_simulacion.py

# Renderizar animación Manim
docker-compose run --rm physics-lab manim -pql /workspace/projects/ejemplo_manim.py PenduloSimple
```

## 📓 Notebooks Incluidos

### 1. Mecánica Clásica

- Tiro parabólico con resistencia del aire
- Péndulo doble (sistema caótico)
- Colisiones elásticas en 2D
- Osciladores acoplados

### 2. Electromagnetismo

- Campo eléctrico de dipolos
- Partículas en campos magnéticos
- Circuitos RLC y resonancia

### 3. Ondas y Óptica

- Ondas viajeras y estacionarias
- Interferencia de doble rendija
- Difracción de rendija simple

## 🎬 Animaciones Manim

```bash
# Calidad baja (rápido)
manim -pql ejemplo_manim.py NombreEscena

# Calidad alta (1080p)
manim -pqh ejemplo_manim.py NombreEscena

# Todas las escenas
manim -pql ejemplo_manim.py -a
```

Escenas disponibles:

- `PenduloSimple` - Péndulo con ecuación del período
- `OndaSinusoidal` - Onda viajera animada
- `CampoElectrico` - Líneas de campo de dipolo
- `MRU` - Movimiento rectilíneo uniforme

## 🔧 Personalización

### Agregar librerías

Edita `Dockerfile` y reconstruye:

```dockerfile
RUN pip install --no-cache-dir nueva-libreria
```

```bash
docker-compose build --no-cache
```

### Agregar proyectos

Coloca tus archivos `.py` o `.ipynb` en la carpeta `projects/`. Aparecerán automáticamente en el menú interactivo.

## 📚 Recursos de Aprendizaje

- [Manim Community Docs](https://docs.manim.community/)
- [3Blue1Brown](https://www.3blue1brown.com/) - Inspiración
- [NumPy User Guide](https://numpy.org/doc/stable/)
- [SciPy Documentation](https://docs.scipy.org/doc/scipy/)

## 🤝 Contribuir

1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/nueva-simulacion`)
3. Commit tus cambios (`git commit -am 'Agrega simulación de X'`)
4. Push a la rama (`git push origin feature/nueva-simulacion`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

---

**¡Happy Simulating! 🚀🔬**
