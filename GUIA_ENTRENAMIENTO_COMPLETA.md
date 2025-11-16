# 🚀 Guía Completa: Entrenar Modelo para Detección en Rayos X

## 📦 Dataset de Kaggle

**Dataset:** X-ray baggage detection - prohibited_items
**Ubicación:** `archive (3)/`
**Formato:** YOLO
**Clases:** 5 clases (gun, knife, bottle, scissors, laptop)

## 🔄 Paso 1: Convertir Dataset YOLO a COCO

ImageAI requiere formato COCO. El script de conversión hace esto automáticamente.

```bash
python convertir_yolo_a_coco.py
```

**Salida esperada:**
```
Procesando dataset train
Encontradas 4342 imágenes
✓ Dataset train convertido:
  - Imágenes: 4342
  - Anotaciones: XXXX
  - Categorías: 5
```

## 🎓 Paso 2: Entrenar el Modelo

```bash
python entrenar_modelo_xray.py
```

**Tiempo estimado:**
- CPU: 4-8 horas
- GPU: 1-3 horas

## 📁 Estructura Final

```
proyecto/
├── archive (3)/              # Dataset original (YOLO)
├── training/
│   ├── datasets/            # Dataset convertido (COCO)
│   │   ├── train/
│   │   │   ├── images/
│   │   │   └── annotations.json
│   │   └── validation/
│   │       ├── images/
│   │       └── annotations.json
│   └── models/              # Modelos entrenados
│       └── detection_model-ex-050--loss-2.345.h5
└── models/
    └── yolov3.pt           # Modelo base
```

## 🔧 Actualizar Detector para Usar Modelo Personalizado

Después del entrenamiento, actualiza `detector.py`:

```python
# En __init__, cambiar:
if modelo_path is None:
    modelo_path = "training/models/detection_model-ex-050--loss-2.345.h5"  # Tu modelo entrenado
```

O mejor aún, detecta automáticamente el mejor modelo:

```python
import glob
modelos_entrenados = glob.glob("training/models/*.h5")
if modelos_entrenados:
    # Usar el más reciente
    modelo_path = max(modelos_entrenados, key=os.path.getctime)
```

## ✅ Verificación

1. **Modelo entrenado existe:**
   ```bash
   dir training\models\*.h5
   ```

2. **Probar detección:**
   ```bash
   python main.py
   ```

3. **Ver logs:**
   - Debe cargar el modelo personalizado
   - Debe detectar armas correctamente

## 🎯 Mejoras Esperadas

Con el modelo personalizado entrenado en rayos X:
- ✅ Detección de armas mejorada
- ✅ Menos falsos positivos
- ✅ Mejor reconocimiento en imágenes de rayos X
- ✅ Precisión específica para objetos prohibidos

## 📊 Monitoreo

Durante el entrenamiento verás métricas como:
- Loss (pérdida)
- Accuracy (precisión)
- mAP (mean Average Precision)

El modelo se guarda automáticamente después de cada época.

¡Listo para entrenar! 🚀




