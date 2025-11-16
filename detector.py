"""
Módulo de detección de objetos peligrosos en imágenes de rayos X
Utiliza ImageAI con YOLOv3 para detección de objetos
"""

import os
from imageai.Detection import ObjectDetection
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np
import cv2
import sys
from datetime import datetime
import urllib.request
import urllib.error
from pathlib import Path

def log(mensaje, nivel="INFO"):
    """Función de logging con timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", file=sys.stdout, flush=True)

def descargar_modelo_yolov3(ruta_destino):
    """
    Descarga el modelo YOLOv3 desde los servidores de ImageAI
    
    Args:
        ruta_destino: Ruta donde guardar el modelo
        
    Returns:
        bool: True si se descargó correctamente, False en caso contrario
    """
    # URLs alternativas para el modelo YOLOv3
    urls_modelo = [
        "https://github.com/OlafenwaMoses/ImageAI/releases/download/1.0/yolov3.pt",
        "https://github.com/OlafenwaMoses/ImageAI/releases/download/3.0.0-pretrained/yolov3.pt",
    ]
    
    try:
        # Crear directorio si no existe
        directorio = os.path.dirname(ruta_destino)
        if directorio and not os.path.exists(directorio):
            os.makedirs(directorio)
            log(f"Directorio creado: {directorio}")
        
        # Intentar descargar desde cada URL hasta que una funcione
        for i, url_modelo in enumerate(urls_modelo, 1):
            try:
                log(f"Intentando descargar desde URL {i}/{len(urls_modelo)}...")
                log(f"URL: {url_modelo}")
                log("Esto puede tardar varios minutos dependiendo de tu conexión...")
                
                # Variable para rastrear el último porcentaje mostrado
                ultimo_porcentaje = -10
                
                # Descargar con barra de progreso
                def mostrar_progreso(bloques_transferidos, tamano_bloque, tamano_total):
                    nonlocal ultimo_porcentaje
                    if tamano_total > 0:
                        porcentaje = min(100, (bloques_transferidos * tamano_bloque * 100) // tamano_total)
                        # Mostrar cada 5% para mejor feedback
                        if porcentaje >= ultimo_porcentaje + 5:
                            log(f"Progreso de descarga: {porcentaje}% ({bloques_transferidos * tamano_bloque / (1024*1024):.1f} MB)")
                            ultimo_porcentaje = porcentaje
                
                log("Iniciando descarga...")
                urllib.request.urlretrieve(url_modelo, ruta_destino, mostrar_progreso)
                
                # Verificar que se descargó correctamente
                if os.path.exists(ruta_destino):
                    tamaño = os.path.getsize(ruta_destino) / (1024 * 1024)  # MB
                    if tamaño > 100:  # El modelo debería ser > 100 MB
                        log(f"✓ Modelo descargado correctamente ({tamaño:.2f} MB)")
                        return True
                    else:
                        log(f"Advertencia: El archivo descargado es muy pequeño ({tamaño:.2f} MB)", "ERROR")
                        os.remove(ruta_destino)
                        continue
                else:
                    log("ERROR: El modelo no se descargó correctamente", "ERROR")
                    continue
                    
            except urllib.error.HTTPError as e:
                log(f"Error HTTP {e.code} al descargar desde URL {i}: {e.reason}", "ERROR")
                if i < len(urls_modelo):
                    log("Intentando siguiente URL...")
                    continue
                else:
                    raise
            except Exception as e:
                log(f"Error al descargar desde URL {i}: {str(e)}", "ERROR")
                if i < len(urls_modelo):
                    log("Intentando siguiente URL...")
                    continue
                else:
                    raise
        
        return False
            
    except Exception as e:
        log(f"ERROR al descargar modelo: {str(e)}", "ERROR")
        import traceback
        log(f"Traceback: {traceback.format_exc()}", "ERROR")
        return False

class DetectorObjetosPeligrosos:
    """
    Clase para detectar objetos peligrosos en imágenes de rayos X
    """
    
    # Categorías de objetos peligrosos a detectar
    # Basado en el dataset de entrenamiento de rayos X
    OBJETOS_PELIGROSOS = [
        'gun',           # Arma de fuego (clase 0 del dataset)
        'knife',         # Cuchillo (clase 1)
        'bottle',        # Botella/Líquido (clase 2)
        'scissors',      # Tijeras (clase 3)
        # Objetos adicionales del modelo preentrenado
        'pistol', 'rifle', 'weapon', 'firearm',
        'liquid', 'blade', 'sword', 'ammo',
        'ammunition', 'grenade', 'bomb', 'explosive',
    ]
    
    # Mapeo de objetos detectados a categorías peligrosas
    # Clases del dataset de entrenamiento:
    MAPEO_OBJETOS = {
        # Clases del dataset de rayos X (prioritarias)
        'gun': 'arma',              # Clase 0 - Arma de fuego
        'knife': 'arma blanca',     # Clase 1 - Cuchillo
        'bottle': 'líquido',        # Clase 2 - Botella/Líquido
        'scissors': 'arma blanca',  # Clase 3 - Tijeras
        'laptop': None,             # Clase 4 - Laptop (no peligroso)
        
        # Objetos adicionales del modelo preentrenado
        'person': None,
        'backpack': None,
        'handbag': None,
        'suitcase': None,
        'pistol': 'arma',
        'rifle': 'arma',
        'weapon': 'arma',
        'firearm': 'arma',
        'blade': 'arma blanca',
        'sword': 'arma blanca',
        'ammo': 'arma',
        'ammunition': 'arma',
        'grenade': 'explosivo',
        'bomb': 'explosivo',
        'explosive': 'explosivo',
        'liquid': 'líquido',
    }
    
    def __init__(self, modelo_path=None):
        """
        Inicializa el detector de objetos
        
        Args:
            modelo_path: Ruta al modelo YOLOv3 (opcional, se descarga si no existe)
        """
        log("=" * 60)
        log("INICIANDO DETECTOR DE OBJETOS PELIGROSOS")
        log("=" * 60)
        
        try:
            # Crear directorio de modelos si no existe
            if not os.path.exists("models"):
                log("Creando directorio 'models'...")
                os.makedirs("models")
            
            # Buscar modelo personalizado entrenado primero
            modelo_personalizado = None
            usar_custom = False
            
            if modelo_path is None:
                # Buscar modelos entrenados en training/models
                if os.path.exists("training/models"):
                    import glob
                    modelos_entrenados = glob.glob("training/models/*.h5")
                    if modelos_entrenados:
                        # Usar el más reciente
                        modelo_personalizado = max(modelos_entrenados, key=os.path.getctime)
                        modelo_path = modelo_personalizado
                        usar_custom = True
                        log(f"✓ Modelo personalizado encontrado: {os.path.basename(modelo_personalizado)}")
                        log("✓ Usando modelo personalizado entrenado en rayos X")
                
                # Si no hay modelo personalizado, usar el preentrenado
                if modelo_personalizado is None:
                    modelo_path = "models/yolov3.pt"
                    log("ℹ Usando modelo preentrenado YOLOv3 (no se encontró modelo personalizado)")
            else:
                # Si se especifica una ruta, verificar si es personalizado
                if modelo_path.endswith('.h5'):
                    usar_custom = True
            
            # Crear el detector apropiado
            if usar_custom:
                log("Creando instancia de CustomObjectDetection...")
                from imageai.Detection.Custom import CustomObjectDetection
                self.detector = CustomObjectDetection()
                log("Configurando modelo YOLOv3...")
                self.detector.setModelTypeAsYOLOv3()
            else:
                log("Creando instancia de ObjectDetection...")
                self.detector = ObjectDetection()
                log("Configurando modelo YOLOv3...")
                self.detector.setModelTypeAsYOLOv3()
            
            log(f"Ruta del modelo: {modelo_path}")
            
            # Convertir a ruta absoluta
            modelo_path = os.path.abspath(modelo_path)
            log(f"Ruta absoluta: {modelo_path}")
            
            # Verificar si el modelo existe
            if os.path.exists(modelo_path):
                tamaño = os.path.getsize(modelo_path) / (1024 * 1024)  # MB
                log(f"Modelo encontrado ({tamaño:.2f} MB)")
            else:
                # Solo descargar si es el modelo preentrenado
                if not modelo_path.endswith('.h5'):
                    log("Modelo NO encontrado - Descargando automáticamente (~250 MB)")
                    log("Esto puede tardar varios minutos dependiendo de tu conexión...")
                    
                    # Descargar modelo manualmente
                    if not descargar_modelo_yolov3(modelo_path):
                        raise FileNotFoundError(
                            "No se pudo descargar el modelo. "
                            "Verifica tu conexión a internet e intenta de nuevo."
                        )
                else:
                    raise FileNotFoundError(
                        f"Modelo personalizado no encontrado: {modelo_path}\n"
                        "Ejecuta primero: python entrenar_modelo_xray.py"
                    )
            
            # Establecer la ruta del modelo
            log("Estableciendo ruta del modelo...")
            self.detector.setModelPath(modelo_path)
            
            # Si es modelo personalizado, cargar también el archivo JSON de clases
            if usar_custom:
                # Buscar archivo JSON de clases (ImageAI lo genera automáticamente)
                json_path = modelo_path.replace('.h5', '.json')
                if os.path.exists(json_path):
                    log(f"Cargando clases desde: {os.path.basename(json_path)}")
                    self.detector.setJsonPath(json_path)
                else:
                    # Buscar en el directorio de training/models
                    json_alt = os.path.join("training/models", os.path.basename(json_path))
                    if os.path.exists(json_alt):
                        log(f"Cargando clases desde: {os.path.basename(json_alt)}")
                        self.detector.setJsonPath(json_alt)
                    else:
                        log("⚠️ Archivo JSON de clases no encontrado - ImageAI lo generará automáticamente", "WARNING")
            
            # Cargar modelo (esto es lo que tarda)
            log("Cargando modelo en memoria... (esto puede tardar 10-30 segundos)")
            log("Por favor espera...")
            
            # Intentar cargar el modelo según la versión de ImageAI
            # La versión 3.0.3 no acepta parámetros en loadModel()
            try:
                # Versión nueva de ImageAI (sin parámetros)
                log("Intentando cargar modelo sin parámetros...")
                self.detector.loadModel()
            except TypeError as e:
                log(f"Error con loadModel() sin parámetros: {e}", "ERROR")
                # Intentar con parámetros si es necesario
                try:
                    log("Intentando con detection_speed...")
                    self.detector.loadModel(detection_speed="normal")
                except TypeError:
                    try:
                        log("Intentando con speed...")
                        self.detector.loadModel(speed="normal")
                    except Exception as e2:
                        log(f"Error al cargar modelo: {e2}", "ERROR")
                        raise
            
            log("✓ Modelo cargado exitosamente")
            log("=" * 60)
            
        except Exception as e:
            log(f"ERROR al inicializar detector: {str(e)}", "ERROR")
            log(f"Tipo de error: {type(e).__name__}", "ERROR")
            import traceback
            log(f"Traceback: {traceback.format_exc()}", "ERROR")
            raise
        
    def _preprocesar_imagen_rayos_x(self, ruta_imagen):
        """
        Preprocesa una imagen de rayos X para mejorar la detección
        
        Args:
            ruta_imagen: Ruta a la imagen original
            
        Returns:
            str: Ruta a la imagen preprocesada
        """
        try:
            # Cargar imagen
            img = cv2.imread(ruta_imagen)
            if img is None:
                return ruta_imagen  # Si no se puede cargar, retornar original
            
            # Convertir a escala de grises si es necesario
            if len(img.shape) == 3:
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            else:
                gray = img
            
            # Mejorar contraste (CLAHE - Contrast Limited Adaptive Histogram Equalization)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            enhanced = clahe.apply(gray)
            
            # Convertir de vuelta a BGR para ImageAI
            enhanced_bgr = cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)
            
            # Guardar imagen preprocesada
            ruta_preprocesada = "temp_preprocessed.jpg"
            cv2.imwrite(ruta_preprocesada, enhanced_bgr)
            
            return ruta_preprocesada
        except Exception as e:
            print(f"Advertencia: No se pudo preprocesar la imagen: {e}")
            return ruta_imagen  # Retornar original si hay error
    
    def detectar_objetos(self, ruta_imagen, imagen_salida=None, mostrar_todo=False, preprocesar=False):
        """
        Detecta objetos peligrosos en una imagen de rayos X
        
        Args:
            ruta_imagen: Ruta a la imagen de entrada
            imagen_salida: Ruta donde guardar la imagen con detecciones (opcional)
            mostrar_todo: Si True, muestra todos los objetos detectados; 
                         si False, solo objetos peligrosos
            preprocesar: Si True, aplica preprocesamiento para mejorar detección en rayos X
        
        Returns:
            dict: Diccionario con información de los objetos detectados
        """
        log("=" * 60)
        log("INICIANDO DETECCION DE OBJETOS")
        log(f"Imagen: {ruta_imagen}")
        
        try:
            # Verificar que la imagen existe
            if not os.path.exists(ruta_imagen):
                log(f"ERROR: La imagen no existe: {ruta_imagen}", "ERROR")
                raise FileNotFoundError(f"Imagen no encontrada: {ruta_imagen}")
            
            tamaño = os.path.getsize(ruta_imagen) / 1024  # KB
            log(f"Tamaño de imagen: {tamaño:.2f} KB")
            
            # Preprocesar imagen si se solicita
            imagen_deteccion = ruta_imagen
            if preprocesar:
                log("Preprocesando imagen...")
                imagen_deteccion = self._preprocesar_imagen_rayos_x(ruta_imagen)
                log(f"Imagen preprocesada guardada en: {imagen_deteccion}")
            
            # Detectar objetos en la imagen
            log("Ejecutando detección de objetos...")
            log("Esto puede tardar 10-30 segundos...")
            inicio = datetime.now()
            
            # Reducir umbral para detectar más objetos (especialmente en rayos X)
            # YOLOv3 preentrenado no está optimizado para rayos X, necesita umbral más bajo
            # Para hardware limitado y mejor detección, usar umbral muy bajo
            umbral_minimo = 5  # Reducido a 5% para máxima sensibilidad en rayos X (detectar objetos pequeños)
            log(f"Umbral mínimo de probabilidad: {umbral_minimo}% (optimizado para rayos X - objetos pequeños)")
            
            detecciones = self.detector.detectObjectsFromImage(
                input_image=imagen_deteccion,
                output_image_path=imagen_salida if imagen_salida else "temp_output.jpg",
                minimum_percentage_probability=umbral_minimo
            )
            
            tiempo = (datetime.now() - inicio).total_seconds()
            log(f"Detección completada en {tiempo:.2f} segundos")
            log(f"Total de objetos detectados: {len(detecciones)}")
            
        except Exception as e:
            log(f"ERROR durante la detección: {str(e)}", "ERROR")
            log(f"Tipo de error: {type(e).__name__}", "ERROR")
            import traceback
            log(f"Traceback: {traceback.format_exc()}", "ERROR")
            raise
        
        # Filtrar solo objetos peligrosos
        log("Analizando objetos detectados...")
        objetos_peligrosos = []
        todos_objetos = []
        
        for i, objeto in enumerate(detecciones, 1):
            nombre = objeto["name"].lower()
            probabilidad = objeto["percentage_probability"]
            coordenadas = objeto["box_points"]
            
            log(f"Objeto {i}: {nombre} ({probabilidad:.1f}%)")
            
            info_objeto = {
                'nombre': nombre,
                'probabilidad': probabilidad,
                'coordenadas': coordenadas,
                'categoria': self.MAPEO_OBJETOS.get(nombre, 'desconocido')
            }
            
            todos_objetos.append(info_objeto)
            
            # Verificar si es un objeto peligroso
            es_peligroso = False
            
            # Buscar palabras clave en el nombre
            nombre_lower = nombre.lower()
            for peligroso in self.OBJETOS_PELIGROSOS:
                if peligroso.lower() in nombre_lower:
                    es_peligroso = True
                    log(f"  → Coincidencia con palabra clave: '{peligroso}'", "INFO")
                    break
            
            # También verificar por categoría mapeada
            if info_objeto['categoria']:
                if info_objeto['categoria'] in ['arma', 'arma blanca', 'líquido', 'explosivo']:
                    es_peligroso = True
                    log(f"  → Marcado como peligroso por categoría: {info_objeto['categoria']}", "INFO")
                elif info_objeto['categoria'] == 'revisar':
                    # Objetos que deben revisarse manualmente
                    log(f"  ⚠️ OBJETO PARA REVISAR: {nombre} - puede ser falso positivo", "ALERTA")
            
            # Detección adicional: objetos largos y rectangulares pueden ser armas en rayos X
            # Calcular relación de aspecto del bounding box
            coords = info_objeto['coordenadas']
            ancho = coords[2] - coords[0]
            alto = coords[3] - coords[1]
            if ancho > 0 and alto > 0:
                relacion_aspecto = max(ancho, alto) / min(ancho, alto)
                # Objetos largos (relación > 2.5) pueden ser armas en rayos X
                # Más sensible para detectar fusiles y armas largas
                if relacion_aspecto > 2.5 and probabilidad > 15:
                    # Verificar si no es un objeto conocido seguro
                    objetos_seguros = ['person', 'backpack', 'suitcase', 'handbag']
                    # Laptop puede ser largo pero no es peligroso
                    if 'laptop' not in nombre_lower and not any(seguro in nombre_lower for seguro in objetos_seguros):
                        log(f"  ⚠️ OBJETO LARGO DETECTADO (posible arma): {nombre} - relacion aspecto: {relacion_aspecto:.1f}", "ALERTA")
                        # Si tiene probabilidad media-alta, marcarlo como peligroso
                        if probabilidad > 30:
                            es_peligroso = True
                            log(f"  → Marcado como peligroso por forma y probabilidad", "ALERTA")
                            # Agregar a categoría si no tiene
                            if not info_objeto['categoria']:
                                info_objeto['categoria'] = 'arma'
            
            if es_peligroso:
                objetos_peligrosos.append(info_objeto)
                log(f"  ⚠️ PELIGROSO detectado: {nombre} ({info_objeto['categoria']})", "ALERTA")
        
        log(f"Total objetos peligrosos: {len(objetos_peligrosos)}")
        log(f"Total objetos detectados: {len(todos_objetos)}")
        
        # Crear imagen con anotaciones mejoradas
        # Usar siempre la imagen original para dibujar (no la preprocesada)
        if imagen_salida:
            if mostrar_todo:
                # Mostrar todos los objetos, pero destacar los peligrosos
                objetos_a_dibujar = todos_objetos
                log(f"Dibujando {len(objetos_a_dibujar)} objeto(s) en la imagen (modo debug: todos los objetos)")
            else:
                # Solo mostrar objetos peligrosos
                objetos_a_dibujar = objetos_peligrosos
                log(f"Dibujando {len(objetos_a_dibujar)} objeto(s) peligroso(s) en la imagen")
            
            self._dibujar_detecciones(ruta_imagen, imagen_salida, objetos_a_dibujar, objetos_peligrosos)
            log(f"Imagen guardada en: {imagen_salida}")
        
        log("=" * 60)
        
        return {
            'objetos_peligrosos': objetos_peligrosos,
            'todos_objetos': todos_objetos,
            'total_peligrosos': len(objetos_peligrosos),
            'total_detectados': len(todos_objetos)
        }
    
    def _dibujar_detecciones(self, imagen_entrada, imagen_salida, objetos, objetos_peligrosos=None):
        """
        Dibuja los cuadros delimitadores y etiquetas en la imagen
        
        Args:
            imagen_entrada: Ruta a la imagen original
            imagen_salida: Ruta donde guardar la imagen anotada
            objetos: Lista de objetos detectados a dibujar
            objetos_peligrosos: Lista de objetos peligrosos (para destacarlos)
        """
        if objetos_peligrosos is None:
            objetos_peligrosos = []
        
        # Crear conjunto de tuplas (nombre, coords) de objetos peligrosos para verificación
        peligrosos_keys = set()
        for obj_p in objetos_peligrosos:
            coords = obj_p['coordenadas']
            key = (obj_p['nombre'].lower(), tuple(coords))
            peligrosos_keys.add(key)
        
        # Cargar imagen
        img = Image.open(imagen_entrada)
        draw = ImageDraw.Draw(img)
        
        # Colores: rojo para objetos peligrosos, azul para otros
        color_peligroso = (255, 0, 0)  # Rojo
        color_normal = (0, 255, 0)  # Verde
        
        try:
            # Intentar cargar fuente más grande para mejor visibilidad
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            try:
                font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 20)
            except:
                font = ImageFont.load_default()
        
        for obj in objetos:
            coords = obj['coordenadas']
            nombre = obj['nombre']
            prob = obj['probabilidad']
            categoria = obj['categoria']
            
            # Determinar si es peligroso
            nombre_lower = nombre.lower()
            
            # Verificar si está en la lista de peligrosos
            coords_key = tuple(coords)
            obj_key = (nombre_lower, coords_key)
            es_peligroso_en_lista = obj_key in peligrosos_keys if peligrosos_keys else False
            
            # Verificar por categoría o palabras clave
            es_peligroso_categoria = categoria in ['arma', 'arma blanca', 'líquido', 'explosivo'] or \
                          any(p.lower() in nombre_lower for p in self.OBJETOS_PELIGROSOS)
            
            es_peligroso = es_peligroso_en_lista or es_peligroso_categoria
            
            # Determinar color y grosor
            # Si estamos en modo "mostrar_todo" y hay lista de peligrosos, usar colores diferentes
            if objetos_peligrosos and len(objetos) > len(objetos_peligrosos):
                # Modo debug: mostrar todos con colores diferentes
                if es_peligroso:
                    color = color_peligroso  # Rojo para peligrosos
                    grosor_linea = 4
                else:
                    color = (0, 150, 255)  # Naranja/azul claro para no peligrosos
                    grosor_linea = 2
            else:
                # Modo normal: solo peligrosos en rojo
                if es_peligroso:
                    color = color_peligroso
                    grosor_linea = 4
                else:
                    # Si no es peligroso y estamos en modo solo peligrosos, no dibujar
                    continue
            
            # Dibujar rectángulo
            draw.rectangle(
                [coords[0], coords[1], coords[2], coords[3]],
                outline=color,
                width=grosor_linea
            )
            
            # Texto de etiqueta más visible
            etiqueta = f"{nombre.upper()} {prob:.0f}%"
            if categoria and categoria != 'desconocido':
                etiqueta = f"{categoria.upper()}: {nombre.upper()}"
            
            # Calcular posición del texto (arriba del rectángulo)
            texto_y = max(coords[1] - 30, 10)  # Asegurar que no se salga de la imagen
            
            # Fondo para el texto (más grande)
            bbox_texto = draw.textbbox((coords[0], texto_y), etiqueta, font=font)
            draw.rectangle(
                [bbox_texto[0] - 8, bbox_texto[1] - 4, bbox_texto[2] + 8, bbox_texto[3] + 4],
                fill=color,
                outline=color
            )
            
            # Texto en blanco para mejor contraste
            draw.text(
                (coords[0], texto_y),
                etiqueta,
                fill=(255, 255, 255),
                font=font
            )
        
        # Guardar imagen
        img.save(imagen_salida)
        
    def es_objeto_peligroso(self, nombre_objeto):
        """
        Verifica si un objeto es considerado peligroso
        
        Args:
            nombre_objeto: Nombre del objeto a verificar
            
        Returns:
            bool: True si es peligroso, False en caso contrario
        """
        nombre_lower = nombre_objeto.lower()
        
        # Verificar en lista de objetos peligrosos
        for peligroso in self.OBJETOS_PELIGROSOS:
            if peligroso in nombre_lower:
                return True
        
        # Verificar en mapeo
        categoria = self.MAPEO_OBJETOS.get(nombre_lower)
        if categoria and categoria in ['arma', 'arma blanca', 'líquido']:
            return True
        
        return False

