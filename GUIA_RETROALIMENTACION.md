# 🔄 Sistema de Retroalimentación - Guía Completa

## 🎯 ¿Qué es?

Sistema que permite **marcar manualmente objetos** que el detector no encontró, para que el sistema aprenda y mejore.

## 🚀 Cómo Usar

### Paso 1: Procesar Imagen Normalmente

1. Ejecuta `python main.py`
2. Selecciona una imagen
3. Espera a que el sistema detecte objetos

### Paso 2: Si Faltan Objetos, Marcarlos Manualmente

1. Haz clic en **"✏️ Marcar Objetos Manualmente"**
2. Se abrirá una ventana con la imagen
3. **Arrastra el mouse** para crear recuadros alrededor de objetos que faltaron
4. Selecciona el **tipo de objeto**:
   - Arma de fuego
   - Arma blanca (cuchillo)
   - Líquido/Botella
   - Otro objeto peligroso

### Paso 3: Guardar Anotaciones

1. Haz clic en **"Guardar y Aplicar"**
2. Las anotaciones se guardan automáticamente
3. Se aplican a la imagen actual
4. El sistema las usará para mejorar

## 📁 Archivos Creados

Las anotaciones se guardan en:
```
anotaciones_manuales/
  └── nombre_imagen_manual.json
```

## 🔄 Cómo Funciona el Aprendizaje

1. **Anotaciones Guardadas**: Se guardan en formato JSON
2. **Análisis de Patrones**: El sistema analiza las anotaciones
3. **Mejora Automática**: Ajusta umbrales y parámetros
4. **Uso en Detección**: Las anotaciones se usan en futuras detecciones

## 📊 Beneficios

- ✅ **Corrige errores** del detector
- ✅ **Mejora con el tiempo** (más anotaciones = mejor detección)
- ✅ **Aprende patrones** de objetos que se pierden
- ✅ **Exporta datos** para entrenamiento futuro

## 🎨 Colores de Marcado Manual

- **Rojo**: Arma de fuego
- **Naranja**: Arma blanca (cuchillo)
- **Amarillo**: Líquido/Botella
- **Azul**: Otro objeto peligroso

## 📝 Ejemplo de Uso

1. Sistema detecta: 1 pistola, 1 botella
2. Tú ves: 1 pistola, 1 cuchillo, 1 botella, 1 pistola pequeña
3. Abres marcador manual
4. Marcas el cuchillo y la pistola pequeña
5. Guardas
6. El sistema ahora muestra los 4 objetos

## 🔧 Análisis de Anotaciones

Para ver estadísticas de tus anotaciones:

```bash
python sistema_retroalimentacion.py
```

Esto mostrará:
- Total de anotaciones
- Categorías más marcadas
- Tamaños promedio de objetos
- Patrones encontrados

## 📤 Exportar para Entrenamiento

Las anotaciones se pueden exportar para entrenar un modelo mejorado:

```bash
python sistema_retroalimentacion.py
# Selecciona 's' cuando pregunte
```

Se creará: `anotaciones_manuales/export_entrenamiento.json`

## ⚙️ Configuración Avanzada

El sistema automáticamente:
- Carga anotaciones manuales al detectar
- Ajusta umbrales basado en patrones
- Mejora detección de objetos pequeños
- Aprende de tus correcciones

## 🎯 Resultado Final

Con retroalimentación:
- ✅ Detección más precisa
- ✅ Menos falsos negativos
- ✅ Mejor detección de objetos pequeños
- ✅ Sistema que mejora con el tiempo

¡El sistema aprende de tus correcciones! 🚀




