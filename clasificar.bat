@echo off
REM clasificar.bat - Ejecuta el clasificador de fotos con CLIP
REM Coloca este .bat en la misma carpeta que clasificar.py y config.py.

SETLOCAL EnableDelayedExpansion
cd /d "%~dp0"

echo.
echo [INFO] Directorio de trabajo: %cd%

echo [INFO] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no está instalado o no está en PATH.
    echo Instala Python 3.8+ y marca la casilla "Add Python to PATH".
    pause
    exit /b 1
)

echo [INFO] Instalando dependencias (si no existen)...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo [ERROR] No se pudo actualizar pip. Revisa tu instalación de Python.
    pause
    exit /b 1
)

REM open_clip se instala desde open_clip_torch.
python -m pip install pillow open_clip_torch
if errorlevel 1 (
    echo [ERROR] Falló la instalación de dependencias.
    pause
    exit /b 1
)

REM Opcional: instalar torch (usa CPU por defecto). Si necesitas GPU, instala desde https://pytorch.org
python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

if errorlevel 1 (
    echo [WARN] No se instaló torch con el repo de CPU. Puede que ya esté instalado o que no soporte tu configuración.
)

set "PY_CMD=python" 

REM Ejecutar el script clasificar.py con argumentos pasados por línea de comandos.
%PY_CMD% clasificar.py %*

if errorlevel 1 (
    echo [ERROR] clasificar.py devolvió un error.
    pause
    exit /b 1
)

echo [OK] Proceso terminado.
pause
ENDLOCAL
