# 🎯 Entrenar Modelo Personalizado para Rayos X

## 📋 Pasos para Entrenar el Modelo

### Paso 1: Convertir Dataset YOLO a COCO

El dataset de Kaggle está en formato YOLO. ImageAI necesita formato COCO.

```bash
python convertir_yolo_a_coco.py
```

**Esto hará:**
- Convertir imágenes y labels de YOLO a COCO
- Crear estructura en `training/datasets/`
- Generar archivos `annotations.json` en formato COCO

### Paso 2: Verificar la Conversión

Verifica que se crearon los archivos:

```
training/datasets/
├── train/
│   ├── images/        (imágenes de entrenamiento)
│   └── annotations.json
└── validation/
    ├── images/        (imágenes de validación)
    └── annotations.json
```

### Paso 3: Entrenar el Modelo

```bash
python entrenar_modelo_xray.py
```

**Configuración:**
- **Modelo base:** YOLOv3 preentrenado
- **Épocas:** 50 (ajustable)
- **Batch size:** 8 (ajustar según GPU/RAM)
- **Clases:** gun, knife, bottle, scissors, laptop

### Paso 4: Usar el Modelo Entrenado

Después del entrenamiento, el modelo se guardará en:
```
training/models/
```

Actualiza `detector.py` para usar el modelo personalizado.

## 📊 Dataset

**Fuente:** Kaggle - X-ray baggage detection
**Formato original:** YOLO
**Clases:**
- 0: Gun (arma de fuego)
- 1: Knife (cuchillo)
- 2: Bottle (botella/líquido)
- 3: Scissors (tijeras)
- 4: Laptop (laptop)

**Estadísticas:**
- Train: ~4,300 imágenes
- Test/Validation: ~883 imágenes
- Total: ~5,200 imágenes

## ⚙️ Configuración del Entrenamiento

### Ajustar Parámetros

Edita `entrenar_modelo_xray.py`:

```python
trainer.setTrainConfig(
    object_names_array=object_names,
    batch_size=8,        # Aumentar si tienes GPU potente
    num_experiments=50,  # Más épocas = mejor precisión (pero más tiempo)
    train_from_pretrained_model=modelo_base
)
```

### Requisitos de Hardware

**Mínimo:**
- RAM: 8GB
- Disco: 10GB libres
- Tiempo: 4-8 horas (CPU)

**Recomendado:**
- GPU NVIDIA con 4GB+ VRAM
- RAM: 16GB+
- Disco: 20GB libres
- Tiempo: 1-3 horas (GPU)

## 🔧 Solución de Problemas

### Error: "No se encuentra annotations.json"

Ejecuta primero:
```bash
python convertir_yolo_a_coco.py
```

### Error: "Out of memory"

Reduce el `batch_size` en `entrenar_modelo_xray.py`:
```python
batch_size=4  # o incluso 2
```

### Error: "Modelo base no encontrado"

El modelo YOLOv3 se descargará automáticamente. Asegúrate de tener conexión a internet.

### Entrenamiento muy lento

- Usa GPU si está disponible
- Reduce el número de imágenes (muestreo)
- Reduce `batch_size`

## 📈 Monitoreo del Entrenamiento

Durante el entrenamiento verás:
- Progreso por época
- Pérdida (loss) en entrenamiento y validación
- Métricas de precisión

El modelo se guarda automáticamente después de cada época.

## ✅ Verificar el Modelo Entrenado

Después del entrenamiento:

1. **Ubicación del modelo:**
   ```
   training/models/detection_model-ex-XXX--loss-X.XXX.h5
   ```

2. **Actualizar detector.py:**
   ```python
   modelo_path = "training/models/detection_model-ex-050--loss-2.345.h5"
   ```

3. **Probar el modelo:**
   ```bash
   python main.py
   ```

## 🎯 Resultados Esperados

Con este dataset y configuración, deberías obtener:
- **Precisión:** 70-85% (depende del entrenamiento)
- **Detección de armas:** Mejorada significativamente vs modelo preentrenado
- **Falsos positivos:** Reducidos con entrenamiento específico

## 📝 Notas Importantes

1. **Primera ejecución:** El entrenamiento puede tardar varias horas
2. **Espacio en disco:** Asegúrate de tener suficiente espacio
3. **Backup:** Haz backup del modelo entrenado
4. **Validación:** Prueba el modelo con imágenes nuevas antes de usar en producción

## 🚀 Próximos Pasos

1. ✅ Convertir dataset: `python convertir_yolo_a_coco.py`
2. ✅ Entrenar modelo: `python entrenar_modelo_xray.py`
3. ✅ Actualizar detector.py para usar modelo personalizado
4. ✅ Probar con imágenes nuevas

¡Buena suerte con el entrenamiento! 🎉




