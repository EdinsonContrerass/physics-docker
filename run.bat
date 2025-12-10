@echo off
cd /d "%~dp0"
title Physics Simulation Lab

:MENU
cls
echo.
echo  ========================================================
echo            PHYSICS SIMULATION LAB - Docker
echo  ========================================================
echo.
echo   [1] Construir imagen Docker (primera vez)
echo   [2] Iniciar terminal con menu interactivo
echo   [3] Iniciar Jupyter Lab
echo   [4] Abrir carpeta de proyectos
echo   [5] Abrir carpeta de media
echo   [6] Detener contenedores
echo   [7] Limpiar Docker
echo   [0] Salir
echo.
echo  ========================================================
echo.
set /p "opcion=  Selecciona una opcion: "

if "%opcion%"=="1" goto BUILD
if "%opcion%"=="2" goto TERMINAL
if "%opcion%"=="3" goto JUPYTER
if "%opcion%"=="4" goto PROYECTOS
if "%opcion%"=="5" goto MEDIA
if "%opcion%"=="6" goto STOP
if "%opcion%"=="7" goto CLEAN
if "%opcion%"=="0" goto EXIT

echo.
echo  Opcion no valida.
timeout /t 2 >nul
goto MENU

:BUILD
cls
echo.
echo  ========================================================
echo   CONSTRUYENDO IMAGEN DOCKER
echo  ========================================================
echo.
echo   Esto puede tomar 10-20 minutos...
echo.
docker-compose build physics-lab
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo  ERROR: La construccion fallo.
    echo  Verifica que Docker Desktop este corriendo.
    pause
    goto MENU
)
echo.
echo  Construccion completada!
pause
goto MENU

:TERMINAL
cls
echo.
echo  ========================================================
echo   INICIANDO TERMINAL INTERACTIVA
echo  ========================================================
echo.
echo   Se abrira el menu interactivo de Physics Lab.
echo   Escribe 'exit' para salir del contenedor.
echo.
docker-compose run --rm physics-lab python /workspace/projects/menu.py
goto MENU

:JUPYTER
cls
echo.
echo  ========================================================
echo   INICIANDO JUPYTER LAB
echo  ========================================================
echo.
echo   Iniciando servidor Jupyter...
echo.
echo   Cuando este listo, abre en tu navegador:
echo   http://localhost:8888/lab?token=physics2024
echo.
echo   Para detener: Presiona Ctrl+C
echo.
echo  ========================================================
echo.

start /b cmd /c "timeout /t 8 >nul && start http://localhost:8888/lab?token=physics2024"

docker-compose up jupyter

echo.
echo  Jupyter detenido.
pause
goto MENU

:PROYECTOS
start "" "%~dp0projects"
goto MENU

:MEDIA
start "" "%~dp0media"
goto MENU

:STOP
cls
echo.
echo  Deteniendo contenedores...
docker-compose down
echo.
echo  Contenedores detenidos.
pause
goto MENU

:CLEAN
cls
echo.
echo  ========================================================
echo   LIMPIEZA DE DOCKER
echo  ========================================================
echo.
set /p "confirmar=  Eliminar imagen? (s/n): "
if /i "%confirmar%"=="s" (
    docker-compose down --rmi all
    docker system prune -f
    echo  Limpieza completada.
)
pause
goto MENU

:EXIT
echo.
echo  Hasta pronto!
exit /b 0
