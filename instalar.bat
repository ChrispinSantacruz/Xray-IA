@echo off
echo ========================================
echo Instalacion del Sistema de Deteccion
echo ========================================
echo.

echo [1/4] Verificando Python...
python --version
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH
    pause
    exit /b 1
)
echo.

echo [2/4] Creando entorno virtual (opcional pero recomendado)...
if not exist venv (
    python -m venv venv
    echo Entorno virtual creado.
) else (
    echo Entorno virtual ya existe.
)
echo.

echo [3/4] Instalando dependencias...
echo Esto puede tomar varios minutos...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Fallo la instalacion de dependencias
    pause
    exit /b 1
)
echo.

echo [4/4] Verificando instalacion...
python -c "import imageai; print('✓ ImageAI instalado correctamente')"
python -c "import torch; print('✓ PyTorch instalado correctamente')"
python -c "import cv2; print('✓ OpenCV instalado correctamente')"
python -c "import PIL; print('✓ Pillow instalado correctamente')"
echo.

echo ========================================
echo Instalacion completada!
echo ========================================
echo.
echo Para ejecutar la aplicacion:
echo   python main.py
echo.
echo El modelo YOLOv3 se descargara automaticamente
echo la primera vez que ejecutes la aplicacion.
echo.
pause




