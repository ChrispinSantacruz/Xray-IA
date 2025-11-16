# 🚀 Guía Completa: Entrenar en Google Colab

## 📋 Pasos Rápidos

### 1. Abrir Google Colab

1. Ve a: https://colab.research.google.com/
2. Crea un nuevo notebook
3. Ve a **Runtime > Change runtime type > GPU** (T4 gratis)

### 2. Subir el Notebook

1. Descarga `Entrenar_Modelo_Colab.ipynb` desde tu proyecto
2. En Colab: **File > Upload notebook**
3. Sube el archivo `.ipynb`

### 3. Subir el Dataset

**Opción A: Subir ZIP directamente**
- Comprime la carpeta `archive (3)` en un ZIP
- En Colab, ejecuta la celda "Paso 2: Subir Dataset"
- Sube el archivo ZIP cuando se solicite

**Opción B: Subir a Google Drive**
- Sube `archive (3)` a tu Google Drive
- En Colab, ejecuta la celda para montar Drive
- Ajusta la ruta en el código

### 4. Ejecutar el Entrenamiento

1. Ejecuta todas las celdas en orden (Shift+Enter)
2. El entrenamiento comenzará automáticamente
3. Tiempo estimado: **2-4 horas con GPU**

### 5. Descargar el Modelo

1. Al finalizar, ejecuta la celda "Paso 7"
2. Se descargará un ZIP con el modelo
3. Guarda el ZIP en tu computadora

### 6. Usar el Modelo en tu Proyecto

1. Extrae el ZIP descargado
2. Copia los archivos `.h5` y `.json` a:
   ```
   training/models/
   ```
3. Ejecuta tu aplicación:
   ```bash
   python main.py
   ```
4. El detector detectará automáticamente el modelo personalizado

## ⚙️ Configuración del Entrenamiento

**En Colab (con GPU):**
- Modelo: YOLOv3 completo
- Batch size: 16
- Épocas: 50
- Tiempo: 2-4 horas

**Puedes ajustar:**
- `batch_size=16` → Aumentar a 32 si hay memoria
- `num_experiments=50` → Aumentar para más precisión

## 📊 Monitoreo

Durante el entrenamiento verás:
- Progreso por época
- Loss (pérdida)
- Tiempo estimado
- GPU usage

## ⚠️ Importante

1. **No cierres Colab** durante el entrenamiento
2. **Descarga el modelo** antes de cerrar (se borra todo)
3. **El modelo se guarda** después de cada época
4. **Puedes interrumpir** con Ctrl+C y usar el último modelo

## 🔧 Solución de Problemas

### Error: "No se encuentra el dataset"
- Verifica que subiste el ZIP correctamente
- Revisa que se extrajo en la ubicación correcta

### Error: "Out of memory"
- Reduce `batch_size` a 8 o 4
- Cierra otras pestañas de Colab

### GPU no disponible
- Ve a Runtime > Change runtime type > GPU
- Espera unos minutos si no hay GPUs disponibles

## ✅ Checklist

- [ ] Colab abierto con GPU activada
- [ ] Notebook subido
- [ ] Dataset subido y extraído
- [ ] Conversión completada
- [ ] Entrenamiento iniciado
- [ ] Modelo descargado
- [ ] Modelo copiado a `training/models/`

¡Listo para entrenar en Colab! 🎯




