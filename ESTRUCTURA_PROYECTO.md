# Estructura del Proyecto

## 📁 Organización de Archivos

```
proyecto/
│
├── main.py                 # Aplicación principal con interfaz gráfica
├── detector.py             # Clase de detección de objetos peligrosos
├── asistente.py            # Asistente de consultas sobre normativa
├── config.py               # Archivo de configuración
│
├── ejemplo_uso.py          # Ejemplos de uso del sistema
├── entrenar_modelo.py      # Script para entrenar modelo personalizado
├── descargar_modelo.py     # Script auxiliar para descargar modelos
│
├── requirements.txt        # Dependencias del proyecto
├── README.md              # Documentación principal
├── INSTALACION.md         # Guía de instalación detallada
├── INICIO_RAPIDO.md       # Guía de inicio rápido
├── ESTRUCTURA_PROYECTO.md # Este archivo
│
├── models/                # Modelos descargados (yolov3.pt)
├── test_images/           # Imágenes de prueba
│
└── training/              # Datos y modelos de entrenamiento
    ├── datasets/
    │   ├── train/
    │   │   └── images/
    │   └── validation/
    │       └── images/
    └── models/            # Modelos entrenados personalizados
```

## 📝 Descripción de Archivos

### Archivos Principales

- **main.py**: Interfaz gráfica completa con tkinter
  - Carga de imágenes
  - Detección de objetos
  - Visualización de resultados
  - Consulta al asistente

- **detector.py**: Módulo de detección
  - Clase `DetectorObjetosPeligrosos`
  - Preprocesamiento de imágenes de rayos X
  - Detección usando ImageAI YOLOv3
  - Visualización con cuadros delimitadores

- **asistente.py**: Asistente de normativa
  - Clase `AsistenteNormativa`
  - Base de conocimiento de objetos peligrosos
  - Consultas sobre normativa aeroportuaria
  - Recomendaciones de acción

- **config.py**: Configuración centralizada
  - Parámetros del detector
  - Configuración de interfaz
  - Categorías de objetos
  - Colores y visualización

### Archivos de Ejemplo y Utilidades

- **ejemplo_uso.py**: Ejemplos de uso programático
- **entrenar_modelo.py**: Script para entrenar modelos personalizados
- **descargar_modelo.py**: Utilidad para descargar modelos

### Documentación

- **README.md**: Documentación principal del proyecto
- **INSTALACION.md**: Guía detallada de instalación
- **INICIO_RAPIDO.md**: Guía de inicio rápido
- **ESTRUCTURA_PROYECTO.md**: Este archivo

## 🔧 Componentes del Sistema

### 1. Detección de Objetos
- **Tecnología**: ImageAI con YOLOv3
- **Modelo**: YOLOv3 preentrenado (se descarga automáticamente)
- **Preprocesamiento**: Mejora de contraste para imágenes de rayos X
- **Objetos detectados**: Armas, cuchillos, líquidos, explosivos

### 2. Interfaz Gráfica
- **Framework**: Tkinter (incluido en Python)
- **Características**:
  - Carga de imágenes
  - Visualización con zoom
  - Resultados en tiempo real
  - Consulta al asistente integrada

### 3. Asistente de Normativa
- **Tipo**: Sistema basado en reglas
- **Base de conocimiento**: Normativa aeroportuaria
- **Funcionalidades**:
  - Consultas sobre objetos prohibidos
  - Información sobre restricciones
  - Recomendaciones de acción

## 🎯 Flujo de Trabajo

1. **Usuario carga imagen** → `main.py` → `_cargar_imagen()`
2. **Usuario solicita detección** → `main.py` → `detector.detectar_objetos()`
3. **Detección procesa imagen** → `detector.py` → ImageAI YOLOv3
4. **Resultados mostrados** → Interfaz gráfica + Asistente
5. **Usuario consulta normativa** → `asistente.py` → Respuesta

## 🔄 Extensión del Sistema

### Agregar Nuevos Objetos Peligrosos

Editar `config.py`:
```python
OBJETOS_PELIGROSOS = [
    'gun', 'knife', ..., 'nuevo_objeto'
]

MAPEO_CATEGORIAS = {
    'nuevo_objeto': 'categoria',
    ...
}
```

### Entrenar Modelo Personalizado

1. Preparar dataset en `training/datasets/`
2. Ejecutar `python entrenar_modelo.py preparar`
3. Agregar anotaciones en formato COCO
4. Ejecutar `python entrenar_modelo.py`

### Personalizar Interfaz

Editar `config.py`:
```python
CONFIG_INTERFAZ = {
    'ancho_ventana': 1200,
    'alto_ventana': 800,
    'tema_oscuro': True,
    ...
}
```

## 📊 Datos y Modelos

### Modelos Preentrenados
- Ubicación: `models/yolov3.pt`
- Tamaño: ~250MB
- Descarga: Automática en primera ejecución

### Imágenes de Prueba
- Ubicación: `test_images/`
- Formato: JPG, PNG, BMP
- Uso: Probar el sistema

### Modelos Entrenados
- Ubicación: `training/models/`
- Uso: Modelos personalizados para casos específicos

## 🚀 Próximos Pasos

1. **Probar el sistema**: Ejecutar `python main.py`
2. **Agregar imágenes de prueba**: Colocar en `test_images/`
3. **Personalizar configuración**: Editar `config.py`
4. **Entrenar modelo personalizado**: Seguir `entrenar_modelo.py`




