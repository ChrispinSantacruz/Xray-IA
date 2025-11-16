# Guía de Inicio Rápido

## 🚀 Inicio en 3 Pasos

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación
```bash
python main.py
```

### 3. Usar la aplicación
1. Haga clic en **"Cargar Imagen"**
2. Seleccione una imagen de rayos X de equipaje
3. Haga clic en **"Detectar Objetos"**
4. Vea los resultados con los objetos peligrosos marcados en rojo

## 📋 Características Principales

### Detección Automática
- Detecta armas de fuego (pistolas, rifles)
- Detecta armas blancas (cuchillos, navajas)
- Detecta líquidos y botellas
- Muestra probabilidades de detección
- Marca objetos peligrosos con cuadros rojos

### Asistente de Normativa
- Consulte sobre objetos prohibidos
- Obtenga información sobre normativa aeroportuaria
- Reciba recomendaciones de acción

## 🖼️ Formato de Imágenes

El sistema acepta:
- JPG, JPEG
- PNG
- BMP
- GIF

**Recomendado:** Imágenes de rayos X en formato JPG o PNG

## 💡 Ejemplos de Consultas al Asistente

- "¿Qué dice la normativa sobre armas?"
- "¿Puedo llevar líquidos en el equipaje?"
- "Información sobre cuchillos"
- "¿Los explosivos están permitidos?"

## ⚙️ Configuración Avanzada

Edite `config.py` para personalizar:
- Probabilidad mínima de detección
- Velocidad de procesamiento
- Colores de visualización
- Preprocesamiento de imágenes

## 🐛 Solución de Problemas Rápidos

**Error al cargar modelo:**
- Verifique su conexión a internet (primera vez)
- El modelo se descarga automáticamente (~250MB)

**Detección lenta:**
- Normal en CPU (10-30 segundos por imagen)
- Use GPU para mejor rendimiento

**No detecta objetos:**
- Verifique que la imagen es clara
- Ajuste `probabilidad_minima` en `config.py`
- Pruebe con diferentes imágenes

## 📚 Más Información

- Documentación completa: [README.md](README.md)
- Instalación detallada: [INSTALACION.md](INSTALACION.md)
- Ejemplos de código: `ejemplo_uso.py`




