# Physics Simulation Lab - PowerShell Menu

$Host.UI.RawUI.WindowTitle = "Physics Simulation Lab"
Set-Location $PSScriptRoot

function Show-Menu {
    Clear-Host
    Write-Host ""
    Write-Host "  ========================================================" -ForegroundColor Cyan
    Write-Host "           PHYSICS SIMULATION LAB - Docker" -ForegroundColor White
    Write-Host "  ========================================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "   [1] Construir imagen Docker (primera vez)" -ForegroundColor White
    Write-Host "   [2] Iniciar terminal interactiva" -ForegroundColor White
    Write-Host "   [3] Iniciar Jupyter Lab" -ForegroundColor White
    Write-Host "   [4] Abrir carpeta de proyectos" -ForegroundColor White
    Write-Host "   [5] Abrir carpeta de media" -ForegroundColor White
    Write-Host "   [6] Detener contenedores" -ForegroundColor White
    Write-Host "   [7] Limpiar Docker" -ForegroundColor White
    Write-Host "   [0] Salir" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  ========================================================" -ForegroundColor Cyan
    Write-Host ""
}

do {
    Show-Menu
    $opcion = Read-Host "  Selecciona una opcion"
    
    switch ($opcion) {
        "1" {
            Write-Host "`n  CONSTRUYENDO IMAGEN DOCKER`n" -ForegroundColor Yellow
            Write-Host "  Esto puede tomar 10-20 minutos...`n" -ForegroundColor Gray
            docker-compose build
            Write-Host "`n  Construccion completada!" -ForegroundColor Green
            Read-Host "`n  Presiona Enter para continuar"
        }
        "2" {
            Write-Host "`n  INICIANDO TERMINAL INTERACTIVA`n" -ForegroundColor Yellow
            Write-Host "  Comandos utiles:" -ForegroundColor Cyan
            Write-Host "    manim -pql archivo.py NombreEscena"
            Write-Host "    python script.py"
            Write-Host "    jupyter lab --ip=0.0.0.0 --allow-root"
            Write-Host "    exit  (para salir)`n"
            docker-compose run --rm physics-lab
        }
        "3" {
            Write-Host "`n  INICIANDO JUPYTER LAB`n" -ForegroundColor Yellow
            Write-Host "  URL: http://localhost:8888" -ForegroundColor Cyan
            Write-Host "  Token: physics2024`n" -ForegroundColor Cyan
            Write-Host "  Abriendo navegador en 3 segundos..."
            Start-Sleep -Seconds 3
            Start-Process "http://localhost:8888/lab?token=physics2024"
            docker-compose run --rm -p 8888:8888 physics-lab jupyter lab --ip=0.0.0.0 --port=8888 --allow-root --no-browser --ServerApp.token=physics2024
        }
        "4" { Start-Process explorer ".\projects" }
        "5" { Start-Process explorer ".\media" }
        "6" {
            Write-Host "`n  DETENIENDO CONTENEDORES`n" -ForegroundColor Yellow
            docker-compose down
            Write-Host "`n  Contenedores detenidos." -ForegroundColor Green
            Read-Host "`n  Presiona Enter para continuar"
        }
        "7" {
            Write-Host "`n  LIMPIEZA DE DOCKER`n" -ForegroundColor Yellow
            $confirm = Read-Host "  Eliminar imagenes? (s/n)"
            if ($confirm -eq "s") {
                docker-compose down --rmi all
                docker system prune -f
                Write-Host "`n  Limpieza completada." -ForegroundColor Green
            }
            Read-Host "`n  Presiona Enter para continuar"
        }
        "0" { 
            Write-Host "`n  Hasta pronto!`n" -ForegroundColor Cyan
            exit 
        }
        default { 
            Write-Host "`n  Opcion no valida" -ForegroundColor Red
            Start-Sleep -Seconds 1
        }
    }
} while ($true)
