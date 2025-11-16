# Guía de Instalación

## Requisitos del Sistema

- Python 3.7 o superior
- Windows, Linux o macOS
- Mínimo 4GB de RAM (8GB recomendado)
- Espacio en disco: ~2GB para modelos y dependencias

## Instalación Paso a Paso

### 1. Clonar o descargar el repositorio

```bash
# Si usas git
git clone <url-del-repositorio>
cd "inteligencia artificial"

# O simplemente navega a la carpeta del proyecto
```

### 2. Crear un entorno virtual (Recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

**Nota:** La instalación de PyTorch puede tomar varios minutos. Si tienes problemas, puedes instalar PyTorch manualmente desde [pytorch.org](https://pytorch.org/)

### 4. Verificar instalación

```bash
python -c "import imageai; print('ImageAI instalado correctamente')"
python -c "import torch; print('PyTorch instalado correctamente')"
```

### 5. Ejecutar la aplicación

```bash
python main.py
```

## Solución de Problemas

### Error: "No module named 'imageai'"
- Asegúrate de tener el entorno virtual activado
- Reinstala las dependencias: `pip install -r requirements.txt --upgrade`

### Error al descargar el modelo YOLOv3
- El modelo se descarga automáticamente la primera vez (~250MB)
- Asegúrate de tener conexión a internet
- Verifica que tienes espacio suficiente en disco

### Error: "CUDA out of memory"
- El modelo YOLOv3 puede usar mucha memoria
- Cierra otras aplicaciones que usen GPU
- Considera usar un modelo más pequeño (TinyYOLOv3) modificando `detector.py`

### La aplicación es lenta
- Normal en CPU: el procesamiento puede tomar 10-30 segundos por imagen
- Para mejor rendimiento, usa una GPU NVIDIA con CUDA
- Instala PyTorch con soporte CUDA desde [pytorch.org](https://pytorch.org/)

## Uso de GPU (Opcional pero Recomendado)

Para usar GPU NVIDIA:

1. Instala CUDA Toolkit desde [nvidia.com](https://developer.nvidia.com/cuda-downloads)
2. Instala PyTorch con soporte CUDA:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

3. Verifica que PyTorch detecta tu GPU:
```python
import torch
print(torch.cuda.is_available())  # Debe ser True
```

## Estructura de Carpetas

Después de la primera ejecución, se crearán:

```
proyecto/
├── models/           # Modelos descargados (yolov3.pt)
├── training/         # Datos y modelos de entrenamiento personalizado
├── test_images/      # Imágenes de prueba (crear manualmente)
└── temp_deteccion.jpg  # Imagen temporal con detecciones
```

## Próximos Pasos

1. Coloca imágenes de rayos X en la carpeta `test_images/`
2. Ejecuta `python main.py` para usar la interfaz gráfica
3. Consulta `ejemplo_uso.py` para ver ejemplos de código
4. Revisa `entrenar_modelo.py` si quieres entrenar un modelo personalizado




