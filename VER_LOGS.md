# 📋 Cómo Ver los Logs del Sistema

## 🚀 Ejecutar con Logs Visibles

### Opción 1: Usar el Script (Windows)

Ejecuta el archivo `ejecutar.bat` que abrirá una ventana de consola donde verás todos los logs:

```bash
ejecutar.bat
```

### Opción 2: Ejecutar desde Terminal

Abre PowerShell o CMD y ejecuta:

```bash
python main.py
```

**IMPORTANTE:** Ejecuta desde la terminal para ver los logs en tiempo real.

## 📊 Qué Verás en los Logs

### Al Iniciar la Aplicación

```
[HH:MM:SS] [INFO] ============================================================
[HH:MM:SS] [INFO] INICIANDO APLICACION DE DETECCION DE OBJETOS PELIGROSOS
[HH:MM:SS] [INFO] ============================================================
[HH:MM:SS] [INFO] Versión: 1.0 - Modo Simplificado
[HH:MM:SS] [INFO] Interfaz gráfica creada
```

### Al Inicializar el Detector

```
[HH:MM:SS] [INFO] ============================================================
[HH:MM:SS] [INFO] INICIANDO DETECTOR DE OBJETOS PELIGROSOS
[HH:MM:SS] [INFO] Creando instancia de ObjectDetection...
[HH:MM:SS] [INFO] Configurando modelo YOLOv3...
[HH:MM:SS] [INFO] Ruta del modelo: models/yolov3.pt
```

### Si el Modelo NO Existe (Primera Vez)

```
[HH:MM:SS] [INFO] Modelo NO encontrado - Se descargará automáticamente (~250 MB)
[HH:MM:SS] [INFO] Esto puede tardar varios minutos dependiendo de tu conexión...
[HH:MM:SS] [INFO] Cargando modelo en memoria... (esto puede tardar 10-30 segundos)
```

### Si el Modelo Existe

```
[HH:MM:SS] [INFO] Modelo encontrado (248.50 MB)
[HH:MM:SS] [INFO] Cargando modelo en memoria... (esto puede tardar 10-30 segundos)
[HH:MM:SS] [INFO] Por favor espera...
[HH:MM:SS] [INFO] ✓ Modelo cargado exitosamente
```

### Al Procesar una Imagen

```
[HH:MM:SS] [INFO] ============================================================
[HH:MM:SS] [INFO] INICIANDO DETECCION DE OBJETOS
[HH:MM:SS] [INFO] Imagen: ruta/de/la/imagen.jpg
[HH:MM:SS] [INFO] Tamaño de imagen: 1250.50 KB
[HH:MM:SS] [INFO] Preprocesando imagen...
[HH:MM:SS] [INFO] Ejecutando detección de objetos...
[HH:MM:SS] [INFO] Esto puede tardar 10-30 segundos...
[HH:MM:SS] [INFO] Detección completada en 15.32 segundos
[HH:MM:SS] [INFO] Total de objetos detectados: 5
[HH:MM:SS] [INFO] Analizando objetos detectados...
[HH:MM:SS] [INFO] Objeto 1: person (85.3%)
[HH:MM:SS] [INFO] Objeto 2: gun (92.1%)
[HH:MM:SS] [ALERTA]   ⚠️ PELIGROSO detectado: gun (arma)
[HH:MM:SS] [INFO] Total objetos peligrosos: 1
[HH:MM:SS] [INFO] Dibujando 1 objeto(s) en la imagen...
```

## ⚠️ Errores Comunes

### Error: Modelo no descargado

```
[HH:MM:SS] [ERROR] ERROR al inicializar detector: ...
[HH:MM:SS] [ERROR] Tipo de error: FileNotFoundError
```

**Solución:** Verifica tu conexión a internet y ejecuta de nuevo.

### Error: Imagen no encontrada

```
[HH:MM:SS] [ERROR] ERROR: La imagen no existe: ruta/imagen.jpg
```

**Solución:** Verifica que la ruta de la imagen sea correcta.

### Error: Detector no inicializado

```
[HH:MM:SS] [ERROR] ERROR: El detector aún no está inicializado
```

**Solución:** Espera a que el detector termine de cargar (verás "✓ Modelo cargado exitosamente").

## 🔍 Diagnóstico de Problemas

1. **La aplicación se cuelga:**
   - Revisa los logs para ver en qué paso se detiene
   - Si dice "Cargando modelo en memoria", es normal que tarde 10-30 segundos

2. **No detecta objetos:**
   - Revisa los logs para ver cuántos objetos detectó
   - Verifica que la imagen sea clara

3. **Error durante detección:**
   - Los logs mostrarán el error completo
   - Revisa el traceback para más detalles

## 💡 Tips

- **Mantén la ventana de consola abierta** para ver los logs en tiempo real
- **Los logs se muestran inmediatamente** - no hay delay
- **Todos los errores se muestran** con el prefijo [ERROR]
- **El tiempo de procesamiento se muestra** al final de cada detección

## 📝 Guardar Logs

Para guardar los logs en un archivo:

```bash
python main.py > logs.txt 2>&1
```

Los logs se guardarán en `logs.txt`.




