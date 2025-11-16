# 🚀 Guía de Inicio - Paso a Paso

## Instalación Completa

### Opción 1: Instalación Automática (Windows)

1. **Ejecutar el script de instalación:**
```bash
instalar.bat
```

Este script:
- Verifica Python
- Instala todas las dependencias
- Verifica la instalación

### Opción 2: Instalación Manual

#### Paso 1: Verificar Python
```bash
python --version
```
Debe mostrar Python 3.7 o superior.

#### Paso 2: Instalar Dependencias
```bash
pip install -r requirements.txt
```

**Nota:** Esto puede tomar 5-15 minutos dependiendo de tu conexión.

#### Paso 3: Verificar Instalación
```bash
python -c "import imageai; print('ImageAI OK')"
python -c "import torch; print('PyTorch OK')"
python -c "import cv2; print('OpenCV OK')"
```

## Primera Ejecución

### Paso 1: Ejecutar la Aplicación
```bash
python main.py
```

### Paso 2: Descarga Automática del Modelo

La primera vez que ejecutes la aplicación:
1. Se creará la carpeta `models/`
2. Se descargará automáticamente el modelo YOLOv3 (~250MB)
3. Esto puede tomar 2-5 minutos dependiendo de tu conexión
4. **Asegúrate de tener conexión a internet**

### Paso 3: Verificar que el Modelo se Descargó

Después de la primera ejecución, verifica que existe:
```
models/yolov3.pt
```

## Usar la Aplicación

### 1. Cargar una Imagen
- Haz clic en **"📁 Cargar Imagen"**
- Selecciona una imagen de rayos X
- Formatos soportados: JPG, PNG, BMP

### 2. Detectar Objetos
- Haz clic en **"🔍 Detectar Objetos"**
- Espera 10-30 segundos (en CPU)
- Verás los resultados con objetos peligrosos marcados en rojo

### 3. Consultar al Asistente
- Escribe una pregunta en el panel del asistente
- Ejemplo: "¿Qué dice la normativa sobre armas?"
- Presiona Enter o haz clic en "Consultar"

## Solución de Problemas

### Error: "No module named 'imageai'"
```bash
pip install imageai --upgrade
```

### Error: "No module named 'torch'"
```bash
pip install torch torchvision
```

### Error al descargar el modelo
- Verifica tu conexión a internet
- El modelo se descarga automáticamente en la primera ejecución
- Si falla, puedes descargarlo manualmente desde: https://github.com/OlafenwaMoses/ImageAI/releases

### La aplicación es muy lenta
- Normal en CPU: 10-30 segundos por imagen
- Para mejor rendimiento, usa GPU NVIDIA con CUDA
- Instala PyTorch con CUDA desde: https://pytorch.org/

### No detecta objetos
- Verifica que la imagen sea clara
- Prueba con diferentes imágenes
- Ajusta `probabilidad_minima` en `config.py` (línea 8)

## Próximos Pasos

1. **Probar con imágenes de ejemplo:**
   - Coloca imágenes de rayos X en `test_images/`
   - Cárgalas en la aplicación

2. **Personalizar configuración:**
   - Edita `config.py` para ajustar parámetros
   - Cambia colores, probabilidades mínimas, etc.

3. **Entrenar modelo personalizado:**
   - Revisa `entrenar_modelo.py`
   - Prepara tu dataset de imágenes de rayos X
   - Sigue las instrucciones para entrenar

## Estructura Después de la Instalación

```
proyecto/
├── models/
│   └── yolov3.pt          # Modelo descargado (después de primera ejecución)
├── test_images/            # Coloca aquí tus imágenes de prueba
├── main.py                 # Aplicación principal
└── ...
```

## Verificación Final

Ejecuta este comando para verificar que todo está listo:

```bash
python -c "from detector import DetectorObjetosPeligrosos; from asistente import AsistenteNormativa; print('✓ Sistema listo para usar')"
```

Si no hay errores, ¡todo está listo! 🎉




