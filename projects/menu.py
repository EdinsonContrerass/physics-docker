#!/usr/bin/env python3
"""
Physics Lab - Menú Interactivo
Ejecutar dentro del contenedor Docker
"""
import os
import sys
from pathlib import Path

# Colores ANSI
CYAN = '\033[96m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
MAGENTA = '\033[95m'
RESET = '\033[0m'
BOLD = '\033[1m'

PROJECTS_DIR = Path('/workspace/projects')
MEDIA_DIR = Path('/workspace/media')


def limpiar():
    os.system('clear' if os.name != 'nt' else 'cls')


def listar_proyectos():
    """Lista todos los proyectos disponibles."""
    limpiar()
    print(f"\n{CYAN}{'='*60}")
    print(f"  📂 PROYECTOS DISPONIBLES")
    print(f"{'='*60}{RESET}\n")
    
    notebooks = list(PROJECTS_DIR.glob('*.ipynb'))
    scripts = list(PROJECTS_DIR.glob('*.py'))
    
    if notebooks:
        print(f"  {GREEN}📓 Notebooks (.ipynb) - Abrir en Jupyter:{RESET}")
        for i, nb in enumerate(sorted(notebooks), 1):
            size = nb.stat().st_size / 1024
            print(f"     {i}. {nb.name} ({size:.1f} KB)")
    
    print()
    
    if scripts:
        print(f"  {YELLOW}🐍 Scripts Python (.py):{RESET}")
        for i, script in enumerate(sorted(scripts), 1):
            size = script.stat().st_size / 1024
            print(f"     {i}. {script.name} ({size:.1f} KB)")
    
    if not notebooks and not scripts:
        print(f"  {RED}No hay proyectos todavía.{RESET}")
    
    print(f"\n{CYAN}{'='*60}{RESET}")
    input("\n  Presiona Enter para continuar...")


def ejecutar_script():
    """Ejecuta un script Python."""
    limpiar()
    scripts = sorted(PROJECTS_DIR.glob('*.py'))
    
    if not scripts:
        print(f"\n  {RED}No hay scripts Python disponibles.{RESET}")
        input("\n  Presiona Enter para continuar...")
        return
    
    print(f"\n{CYAN}{'='*60}")
    print(f"  🐍 EJECUTAR SCRIPT")
    print(f"{'='*60}{RESET}\n")
    
    for i, script in enumerate(scripts, 1):
        print(f"   [{i}] {script.name}")
    print(f"   [0] Volver")
    
    try:
        opcion = input(f"\n  Selecciona: ")
        if opcion == '0':
            return
        idx = int(opcion) - 1
        if 0 <= idx < len(scripts):
            script = scripts[idx]
            print(f"\n{GREEN}  Ejecutando {script.name}...{RESET}\n")
            print("-" * 60)
            os.system(f'python "{script}"')
            print("-" * 60)
            input("\n  Presiona Enter para continuar...")
    except (ValueError, IndexError):
        print(f"\n  {RED}Opción no válida.{RESET}")


def ejecutar_manim():
    """Ejecuta una escena de Manim."""
    limpiar()
    scripts = sorted(PROJECTS_DIR.glob('*.py'))
    
    print(f"\n{CYAN}{'='*60}")
    print(f"  🎬 RENDERIZAR CON MANIM")
    print(f"{'='*60}{RESET}\n")
    
    for i, script in enumerate(scripts, 1):
        print(f"   [{i}] {script.name}")
    print(f"   [0] Volver")
    
    try:
        opcion = input(f"\n  Selecciona archivo: ")
        if opcion == '0':
            return
        idx = int(opcion) - 1
        if 0 <= idx < len(scripts):
            script = scripts[idx]
            escena = input(f"  Nombre de la escena (o Enter para todas): ").strip()
            calidad = input(f"  Calidad [l=baja, m=media, h=alta] (default=l): ").strip() or 'l'
            
            cmd = f'manim -pq{calidad} "{script}"'
            if escena:
                cmd += f' {escena}'
            else:
                cmd += ' -a'
            
            print(f"\n{GREEN}  Ejecutando: {cmd}{RESET}\n")
            os.system(cmd)
            print(f"\n{GREEN}  Videos guardados en: /workspace/media/{RESET}")
            input("\n  Presiona Enter para continuar...")
    except (ValueError, IndexError):
        print(f"\n  {RED}Opción no válida.{RESET}")


def iniciar_jupyter():
    """Inicia Jupyter Lab."""
    limpiar()
    print(f"\n{CYAN}{'='*60}")
    print(f"  📓 INICIANDO JUPYTER LAB")
    print(f"{'='*60}{RESET}\n")
    print(f"  Abriendo en: {GREEN}http://localhost:8888{RESET}")
    print(f"  Token: {YELLOW}physics2024{RESET}")
    print(f"\n  Presiona Ctrl+C para detener\n")
    os.system('jupyter lab --ip=0.0.0.0 --port=8888 --allow-root --no-browser --ServerApp.token=physics2024')


def ver_media():
    """Lista los archivos multimedia generados."""
    limpiar()
    print(f"\n{CYAN}{'='*60}")
    print(f"  🎥 ARCHIVOS MULTIMEDIA")
    print(f"{'='*60}{RESET}\n")
    
    if not MEDIA_DIR.exists():
        print(f"  {RED}Carpeta media no encontrada.{RESET}")
        input("\n  Presiona Enter para continuar...")
        return
    
    videos = list(MEDIA_DIR.rglob('*.mp4'))
    imagenes = list(MEDIA_DIR.rglob('*.png')) + list(MEDIA_DIR.rglob('*.jpg'))
    
    if videos:
        print(f"  {GREEN}🎬 Videos:{RESET}")
        for v in sorted(videos)[:10]:
            size = v.stat().st_size / (1024*1024)
            print(f"     • {v.name} ({size:.1f} MB)")
    
    if imagenes:
        print(f"\n  {YELLOW}🖼️ Imágenes:{RESET}")
        for img in sorted(imagenes)[:10]:
            size = img.stat().st_size / 1024
            print(f"     • {img.name} ({size:.1f} KB)")
    
    if not videos and not imagenes:
        print(f"  {RED}No hay archivos multimedia todavía.{RESET}")
    
    print(f"\n{CYAN}{'='*60}{RESET}")
    input("\n  Presiona Enter para continuar...")


def info_sistema():
    """Muestra información del sistema."""
    limpiar()
    print(f"\n{CYAN}{'='*60}")
    print(f"  ℹ️  INFORMACIÓN DEL SISTEMA")
    print(f"{'='*60}{RESET}\n")
    
    # Python
    print(f"  {GREEN}Python:{RESET} {sys.version.split()[0]}")
    
    # Librerías
    librerias = ['numpy', 'scipy', 'matplotlib', 'manim', 'sympy', 'jupyter']
    print(f"\n  {GREEN}Librerías instaladas:{RESET}")
    for lib in librerias:
        try:
            module = __import__(lib)
            version = getattr(module, '__version__', 'OK')
            print(f"     ✓ {lib}: {version}")
        except ImportError:
            print(f"     ✗ {lib}: no instalado")
    
    print(f"\n{CYAN}{'='*60}{RESET}")
    input("\n  Presiona Enter para continuar...")


def menu_principal():
    """Menú principal."""
    while True:
        limpiar()
        print(f"""
{CYAN}╔══════════════════════════════════════════════════════════╗
║     🔬 PHYSICS SIMULATION LAB - Menú Interactivo 🔬       ║
╠══════════════════════════════════════════════════════════╣{RESET}
║                                                          ║
║   {GREEN}[1]{RESET} 📂 Ver proyectos disponibles                      ║
║   {GREEN}[2]{RESET} 🐍 Ejecutar script Python                         ║
║   {GREEN}[3]{RESET} 🎬 Renderizar con Manim                           ║
║   {GREEN}[4]{RESET} 📓 Iniciar Jupyter Lab                            ║
║   {GREEN}[5]{RESET} 🎥 Ver archivos multimedia                        ║
║   {GREEN}[6]{RESET} ℹ️  Información del sistema                        ║
║   {RED}[0]{RESET} ❌ Salir                                           ║
║                                                          ║
{CYAN}╚══════════════════════════════════════════════════════════╝{RESET}
""")
        opcion = input(f"  {BOLD}Selecciona una opción:{RESET} ")
        
        if opcion == '1':
            listar_proyectos()
        elif opcion == '2':
            ejecutar_script()
        elif opcion == '3':
            ejecutar_manim()
        elif opcion == '4':
            iniciar_jupyter()
        elif opcion == '5':
            ver_media()
        elif opcion == '6':
            info_sistema()
        elif opcion == '0':
            limpiar()
            print(f"\n  {CYAN}👋 ¡Hasta pronto! Happy Simulating!{RESET}\n")
            break


if __name__ == '__main__':
    menu_principal()
