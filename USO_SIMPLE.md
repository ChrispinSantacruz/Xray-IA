# 🚀 Uso de la Aplicación Simplificada

## Características

- ✅ **Interfaz simple y directa**
- ✅ **Detección automática** al seleccionar imagen
- ✅ **Solo muestra objetos peligrosos** con cuadros rojos
- ✅ **Sin funciones extra** - solo lo esencial

## Cómo Usar

### 1. Ejecutar la Aplicación

```bash
python main.py
```

### 2. Seleccionar Imagen

- Haz clic en el botón **"📁 Seleccionar Imagen de Rayos X"**
- Elige una imagen de rayos X (JPG, PNG, BMP)
- **La detección se ejecuta automáticamente**

### 3. Ver Resultados

- Los objetos peligrosos aparecen **marcados con cuadros rojos**
- Solo se muestran objetos peligrosos (armas, cuchillos, líquidos, etc.)
- En la parte inferior verás:
  - Número de objetos peligrosos detectados
  - Nombre de cada objeto
  - Probabilidad de detección

### 4. Resultados Posibles

**Si hay objetos peligrosos:**
- ⚠️ Verás cuadros rojos alrededor de cada objeto
- Lista de objetos detectados
- Alerta en rojo

**Si no hay objetos peligrosos:**
- ✅ Mensaje verde confirmando que no se detectaron objetos peligrosos
- La imagen se muestra sin marcas

## Qué se Detecta

El sistema detecta y marca en **ROJO**:
- 🔫 Armas de fuego (pistolas, rifles)
- 🔪 Armas blancas (cuchillos, navajas, tijeras)
- 💧 Líquidos y botellas
- 💣 Explosivos
- Otros objetos peligrosos

## Notas Importantes

1. **Primera ejecución:** El modelo YOLOv3 se descarga automáticamente (~250MB)
2. **Tiempo de procesamiento:** 10-30 segundos por imagen (en CPU)
3. **Solo objetos peligrosos:** La interfaz solo muestra objetos peligrosos, no objetos normales
4. **Cuadros rojos:** Todos los objetos peligrosos se marcan con cuadros rojos gruesos

## Solución de Problemas

**No se detectan objetos:**
- Verifica que la imagen sea clara
- Asegúrate de que la imagen muestre objetos visibles
- Prueba con diferentes imágenes

**La aplicación es lenta:**
- Normal en CPU (10-30 segundos)
- Usa GPU para mejor rendimiento

**Error al cargar imagen:**
- Verifica que el formato sea JPG, PNG o BMP
- Asegúrate de que el archivo no esté corrupto

## Archivos

- `main.py` - Aplicación principal (versión simplificada)
- `main_completo.py` - Versión completa con asistente (si la necesitas)
- `detector.py` - Motor de detección

¡Listo para usar! 🎯




