# 💻 Solución para Hardware Limitado (Ryzen 5 3500U + 8GB RAM)

## ⚠️ Limitaciones de tu Hardware

- **CPU:** Ryzen 5 3500U (4 núcleos, sin GPU dedicada)
- **RAM:** 8GB (limitado para entrenamiento profundo)
- **Entrenamiento completo:** NO recomendado (puede tardar días o fallar)

## ✅ Soluciones Recomendadas

### Opción 1: Fine-Tuning Ligero (RECOMENDADO)

**Ventajas:**
- ✅ Entrena solo las últimas capas (mucho más rápido)
- ✅ Usa TinyYOLOv3 (más ligero)
- ✅ Batch size pequeño (2)
- ✅ Pocas épocas (10-20)
- ✅ Tiempo: 1-2 horas

**Ejecutar:**
```bash
python entrenar_modelo_ligero.py
```

**Configuración:**
- Modelo: TinyYOLOv3 (33 MB vs 250 MB)
- Batch size: 2 (mínimo para evitar out of memory)
- Épocas: 10 (prueba inicial)
- Tiempo estimado: 1-2 horas

### Opción 2: Usar Modelo Preentrenado Sin Entrenar

**Ventajas:**
- ✅ No requiere entrenamiento
- ✅ Funciona inmediatamente
- ✅ Usa poco recursos

**Desventajas:**
- ❌ Puede no detectar bien armas en rayos X
- ❌ Falsos positivos/negativos

**Es lo que estás usando actualmente** (YOLOv3 preentrenado)

### Opción 3: Entrenamiento en la Nube (GRATIS)

**Opciones gratuitas:**
- Google Colab (GPU gratis)
- Kaggle Notebooks (GPU gratis)
- Paperspace Gradient (trial gratis)

**Ventajas:**
- ✅ GPU potente gratis
- ✅ No usa tu hardware
- ✅ Entrenamiento completo posible

## 🎯 Recomendación Final

**Para tu hardware, usa Fine-Tuning Ligero:**

1. **Ejecuta fine-tuning ligero:**
   ```bash
   python entrenar_modelo_ligero.py
   ```

2. **Si funciona bien, aumenta épocas:**
   - Edita `entrenar_modelo_ligero.py`
   - Cambia `num_experiments=10` a `num_experiments=20`
   - Vuelve a ejecutar

3. **Si aún no detecta bien:**
   - Considera entrenar en Google Colab (gratis)
   - O usar el modelo preentrenado actual

## 📊 Comparación de Opciones

| Opción | Tiempo | Uso RAM | Precisión | Recomendado |
|--------|--------|---------|-----------|-------------|
| Entrenamiento completo | 4-8 horas | 6-8 GB | Alta | ❌ No |
| Fine-tuning ligero | 1-2 horas | 4-6 GB | Media-Alta | ✅ Sí |
| Modelo preentrenado | 0 horas | 2-3 GB | Baja-Media | ⚠️ Temporal |

## 🚀 Pasos Rápidos

1. **Ver opciones:**
   ```bash
   python buscar_modelo_pretrenado.py
   ```

2. **Fine-tuning ligero:**
   ```bash
   python entrenar_modelo_ligero.py
   ```

3. **Probar modelo:**
   ```bash
   python main.py
   ```

## 💡 Tips para Optimizar

1. **Cierra otras aplicaciones** durante el entrenamiento
2. **Usa batch_size=2** (mínimo)
3. **Reduce imágenes** si es necesario (muestreo)
4. **Monitorea RAM** durante entrenamiento
5. **Usa TinyYOLOv3** en lugar de YOLOv3 completo

## ⚠️ Si Fallan por Memoria

1. Reduce batch_size a 1:
   ```python
   batch_size=1
   ```

2. Reduce número de imágenes:
   - Usa solo una muestra del dataset
   - Ej: 1000 imágenes en lugar de 6000

3. Usa Google Colab:
   - Sube tu dataset
   - Entrena con GPU gratis
   - Descarga el modelo entrenado

¡El fine-tuning ligero debería funcionar en tu hardware! 🎯




