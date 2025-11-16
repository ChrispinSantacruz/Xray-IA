"""
Archivo de configuración para el sistema de detección de objetos peligrosos
"""

# Configuración del detector
CONFIG_DETECTOR = {
    'modelo': 'YOLOv3',  # Opciones: 'YOLOv3', 'TinyYOLOv3'
    'ruta_modelo': 'models/yolov3.pt',
    'probabilidad_minima': 30,  # Porcentaje mínimo de confianza (0-100)
    'velocidad_deteccion': 'normal',  # Opciones: 'fast', 'normal', 'fastest', 'flash'
    'mostrar_todos_objetos': False,  # Si True, muestra todos los objetos, no solo peligrosos
}

# Configuración de la interfaz
CONFIG_INTERFAZ = {
    'ancho_ventana': 1200,
    'alto_ventana': 800,
    'tema_oscuro': True,
    'mostrar_probabilidades': True,
}

# Categorías de objetos peligrosos
OBJETOS_PELIGROSOS = [
    'gun', 'knife', 'scissors', 'pistol', 'rifle', 'weapon',
    'bottle', 'liquid', 'firearm', 'blade', 'sword', 'explosive',
    'bomb', 'grenade'
]

# Mapeo de objetos a categorías de peligro
MAPEO_CATEGORIAS = {
    'person': None,
    'backpack': None,
    'handbag': None,
    'suitcase': None,
    'bottle': 'líquido',
    'gun': 'arma',
    'pistol': 'arma',
    'knife': 'arma blanca',
    'scissors': 'arma blanca',
    'rifle': 'arma',
    'weapon': 'arma',
    'firearm': 'arma',
    'blade': 'arma blanca',
    'sword': 'arma blanca',
    'explosive': 'explosivo',
    'bomb': 'explosivo',
    'grenade': 'explosivo',
}

# Colores para visualización
COLORES = {
    'peligroso': (255, 0, 0),      # Rojo
    'restringido': (255, 165, 0),  # Naranja
    'seguro': (0, 255, 0),         # Verde
    'fondo_texto': (0, 0, 0),      # Negro
    'texto': (255, 255, 255),      # Blanco
}

# Configuración de procesamiento de imágenes
PROCESAMIENTO_IMAGEN = {
    'redimensionar_max': 1920,  # Tamaño máximo para procesamiento
    'mejorar_contraste': True,   # Mejorar contraste para rayos X
    'normalizar': True,          # Normalizar valores de píxeles
}

# Configuración del asistente
CONFIG_ASISTENTE = {
    'mostrar_respuestas_detalladas': True,
    'incluir_acciones_recomendadas': True,
}




