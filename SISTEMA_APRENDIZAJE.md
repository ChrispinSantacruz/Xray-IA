# 🧠 Sistema de Aprendizaje Automático

## 🎯 ¿Cómo Funciona?

El sistema **aprende automáticamente** de las anotaciones manuales que haces:

1. **Marcas objetos manualmente** → Se guardan
2. **Sistema analiza patrones** → Encuentra características comunes
3. **Ajusta parámetros automáticamente** → Mejora la detección
4. **Aplica mejoras** → Futuras detecciones son más precisas

## 📊 Proceso de Aprendizaje

### Paso 1: Anotaciones Manuales
Cuando marcas objetos manualmente:
- Se guardan en `anotaciones_manuales/`
- Se analizan automáticamente
- Se extraen patrones

### Paso 2: Análisis de Patrones
El sistema analiza:
- **Tamaños promedio** de objetos marcados
- **Relaciones de aspecto** (forma de objetos)
- **Categorías más marcadas**
- **Áreas comunes**

### Paso 3: Ajuste Automático
Basado en los patrones, ajusta:
- **Umbral de confianza** (más bajo si hay objetos pequeños)
- **Umbral de IoU** (menos agresivo si se pierden objetos)
- **Relación de aspecto mínima** (ajustada a objetos reales)
- **Probabilidad mínima** (ajustada a tus correcciones)

### Paso 4: Aplicación
Los parámetros ajustados se usan en:
- **Próximas detecciones**
- **Mejor precisión**
- **Menos falsos negativos**

## 🔄 Ciclo de Mejora

```
Marcar Objetos Manualmente
         ↓
Guardar Anotaciones
         ↓
Analizar Patrones
         ↓
Ajustar Parámetros
         ↓
Mejorar Detección Automática
         ↓
Menos Anotaciones Manuales Necesarias
```

## 📈 Ejemplo de Aprendizaje

### Situación Inicial:
- Sistema detecta: 1 pistola grande
- Tú marcas manualmente: 1 cuchillo, 1 pistola pequeña

### Después de Aprendizaje:
- Sistema detecta: 1 pistola grande, 1 cuchillo, 1 pistola pequeña
- **¡Ya no necesitas marcar manualmente!**

## 🎛️ Parámetros que se Ajustan

1. **conf_threshold** (Umbral de confianza)
   - Si marcas objetos pequeños → Se reduce (más sensible)
   - Si marcas objetos grandes → Se mantiene

2. **iou_threshold** (Umbral de IoU para NMS)
   - Si marcas objetos cercanos → Se reduce (menos agresivo)
   - Evita que se eliminen objetos válidos

3. **relacion_aspecto_minima** (Forma de objetos)
   - Si marcas cuchillos → Se ajusta a la forma real
   - Detecta mejor objetos con esa forma

4. **min_probabilidad_peligroso** (Probabilidad mínima)
   - Si marcas objetos con baja confianza → Se reduce
   - Incluye más objetos en detección

## 📁 Archivos del Sistema

- `anotaciones_manuales/*.json` - Anotaciones guardadas
- `anotaciones_manuales/estadisticas_aprendizaje.json` - Parámetros aprendidos
- `sistema_retroalimentacion.py` - Motor de aprendizaje

## 🔍 Ver Estadísticas

Para ver qué ha aprendido el sistema:

```bash
python sistema_retroalimentacion.py
```

Muestra:
- Total de anotaciones
- Categorías más marcadas
- Tamaños promedio
- Parámetros optimizados

## ⚡ Mejora Continua

Cada vez que marcas objetos manualmente:
1. ✅ Se guardan las anotaciones
2. ✅ Se actualizan las estadísticas
3. ✅ Se ajustan los parámetros
4. ✅ Se mejora la detección automática

**El sistema mejora con cada corrección que haces.**

## 🎯 Resultado

Después de varias anotaciones manuales:
- ✅ Detecta mejor objetos pequeños
- ✅ Detecta mejor cuchillos
- ✅ Detecta mejor pistolas pequeñas
- ✅ Menos falsos negativos
- ✅ Más precisión general

**¡El sistema aprende de ti y mejora automáticamente!** 🚀




