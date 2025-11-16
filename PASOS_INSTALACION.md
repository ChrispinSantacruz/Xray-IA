# 📋 Pasos para Montar el Sistema y el Modelo

## ✅ Estado Actual

**Python:** 3.13.3 ✓  
**Pip:** 25.1.1 ✓

**Dependencias instaladas:**
- ✓ Pillow
- ✓ NumPy  
- ✓ Matplotlib
- ✓ Tkinter

**Dependencias faltantes:**
- ✗ ImageAI
- ✗ PyTorch
- ✗ TorchVision
- ✗ OpenCV

---

## 🚀 PASO 1: Instalar Dependencias

### Opción A: Instalación Automática (Recomendado)

Ejecuta en la terminal:
```bash
pip install -r requirements.txt
```

**Tiempo estimado:** 5-15 minutos (depende de tu conexión)

### Opción B: Instalación Manual (Paso a Paso)

```bash
# 1. Instalar PyTorch (base para ImageAI)
pip install torch torchvision

# 2. Instalar ImageAI
pip install imageai

# 3. Instalar OpenCV
pip install opencv-python

# 4. Instalar otras dependencias
pip install pillow numpy matplotlib
```

---

## 🚀 PASO 2: Verificar Instalación

Después de instalar, verifica que todo esté correcto:

```bash
python verificar_instalacion.py
```

Debe mostrar `[OK]` para todos los módulos.

---

## 🚀 PASO 3: Primera Ejecución (Descarga del Modelo)

Ejecuta la aplicación:

```bash
python main.py
```

**Lo que pasará:**
1. Se abrirá la interfaz gráfica
2. El modelo YOLOv3 se descargará automáticamente (~250MB)
3. Se guardará en `models/yolov3.pt`
4. **Asegúrate de tener conexión a internet**

**Tiempo estimado:** 2-5 minutos para descargar el modelo

---

## 🚀 PASO 4: Probar el Sistema

1. **Cargar una imagen:**
   - Haz clic en "📁 Cargar Imagen"
   - Selecciona una imagen de rayos X
   - Formatos: JPG, PNG, BMP

2. **Detectar objetos:**
   - Haz clic en "🔍 Detectar Objetos"
   - Espera 10-30 segundos
   - Verás los objetos peligrosos marcados en rojo

3. **Consultar asistente:**
   - Escribe en el panel del asistente
   - Ejemplo: "¿Qué dice la normativa sobre armas?"

---

## 📁 Estructura Después de la Instalación

```
proyecto/
├── models/
│   └── yolov3.pt          ← Modelo descargado (después del PASO 3)
├── test_images/            ← Coloca aquí imágenes de prueba
├── main.py
├── detector.py
└── ...
```

---

## ⚠️ Solución de Problemas

### Error: "No module named 'imageai'"
```bash
pip install imageai --upgrade
```

### Error: "No module named 'torch'"
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Error al descargar el modelo
- Verifica tu conexión a internet
- El modelo se descarga automáticamente
- Si falla, intenta ejecutar `python main.py` de nuevo

### La aplicación es lenta
- Normal en CPU: 10-30 segundos por imagen
- Para mejor rendimiento, usa GPU NVIDIA

---

## ✅ Checklist de Instalación

- [ ] Python 3.7+ instalado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Verificación exitosa (`python verificar_instalacion.py`)
- [ ] Primera ejecución completada (`python main.py`)
- [ ] Modelo descargado (`models/yolov3.pt` existe)
- [ ] Imagen de prueba cargada
- [ ] Detección funcionando

---

## 🎯 Siguiente: Ejecutar Ahora

Ejecuta este comando para instalar todo:

```bash
pip install -r requirements.txt
```

Luego verifica:

```bash
python verificar_instalacion.py
```

Y finalmente ejecuta:

```bash
python main.py
```

¡Listo! 🚀




