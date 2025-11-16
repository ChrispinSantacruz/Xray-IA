"""
Detector usando YOLOv8 de Hugging Face
Integración con el sistema existente
"""

import os
import cv2
from datetime import datetime

def log(mensaje, nivel="INFO"):
    """Función de logging"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", flush=True)

class DetectorYOLOv8:
    """
    Detector usando modelo YOLOv8 de Hugging Face
    Específico para detección de armas
    También puede usar YOLOv3 para detectar botellas/líquidos
    """
    
    OBJETOS_PELIGROSOS = ['gun', 'knife', 'weapon', 'firearm', 'pistol', 'rifle', 'bottle', 'liquid']
    
    def __init__(self):
        """Inicializa el detector con modelo YOLOv8"""
        log("="*60)
        log("INICIANDO DETECTOR YOLOV8 (HUGGING FACE)")
        log("="*60)
        
        try:
            # Verificar Ultralytics
            try:
                from ultralytics import YOLO
                log("✓ Ultralytics disponible")
            except ImportError:
                log("Instalando Ultralytics...")
                import subprocess
                import sys
                subprocess.check_call([sys.executable, "-m", "pip", "install", "ultralytics", "-q"])
                from ultralytics import YOLO
                log("✓ Ultralytics instalado")
            
            # Buscar modelo
            modelo_paths = [
                "models_huggingface/weapon-detection-yolov8/best.pt",
                "models_huggingface/weapon-detection-yolov8/weights/best.pt",
                "models_huggingface/best.pt"
            ]
            
            modelo_path = None
            for path in modelo_paths:
                if os.path.exists(path):
                    modelo_path = path
                    break
            
            # Si no existe, intentar descargar
            if modelo_path is None:
                log("Modelo no encontrado, descargando desde Hugging Face...")
                modelo_path = self._descargar_modelo()
            
            if modelo_path and os.path.exists(modelo_path):
                log(f"Cargando modelo: {os.path.basename(modelo_path)}")
                self.model = YOLO(modelo_path)
                log("✓ Modelo YOLOv8 cargado exitosamente")
                log("="*60)
            else:
                raise FileNotFoundError("No se pudo encontrar o descargar el modelo")
            
        except Exception as e:
            log(f"ERROR al inicializar detector: {str(e)}", "ERROR")
            import traceback
            log(f"Traceback: {traceback.format_exc()}", "ERROR")
            raise
    
    def _descargar_modelo(self):
        """Descarga el modelo desde Hugging Face"""
        try:
            log("Instalando huggingface_hub...")
            import subprocess
            import sys
            subprocess.check_call([sys.executable, "-m", "pip", "install", "huggingface_hub", "-q"])
            
            from huggingface_hub import hf_hub_download
            
            log("Descargando modelo desde Hugging Face...")
            log("Esto puede tardar varios minutos...")
            
            os.makedirs("models_huggingface", exist_ok=True)
            
            modelo_path = hf_hub_download(
                repo_id="Hadi959/weapon-detection-yolov8",
                filename="best.pt",
                local_dir="./models_huggingface/weapon-detection-yolov8",
                local_dir_use_symlinks=False
            )
            
            log(f"✓ Modelo descargado: {modelo_path}")
            return modelo_path
            
        except Exception as e:
            log(f"Error al descargar: {e}", "ERROR")
            log("Puedes descargar manualmente desde:", "INFO")
            log("https://huggingface.co/Hadi959/weapon-detection-yolov8", "INFO")
            return None
    
    def detectar_objetos(self, ruta_imagen, imagen_salida=None, mostrar_todo=False, preprocesar=False):
        """
        Detecta objetos peligrosos en una imagen
        
        Args:
            ruta_imagen: Ruta a la imagen
            imagen_salida: Ruta donde guardar imagen con detecciones
            mostrar_todo: Si True, muestra todos los objetos detectados
            preprocesar: Ignorado (YOLOv8 no necesita preprocesamiento especial)
        
        Returns:
            Lista de objetos detectados
        """
        log(f"Procesando imagen: {ruta_imagen}")
        
        try:
            # Verificar que la imagen existe
            if not os.path.exists(ruta_imagen):
                raise FileNotFoundError(f"Imagen no encontrada: {ruta_imagen}")
            
            log("Ejecutando deteccion con YOLOv8...")
            
            # Verificar si esta imagen tiene anotaciones manuales guardadas
            # Si las tiene, aumentar sensibilidad para mejor detección
            tiene_anotaciones_guardadas = False
            try:
                nombre_imagen = os.path.basename(ruta_imagen)
                nombre_sin_ext = os.path.splitext(nombre_imagen)[0]
                ruta_anotaciones = f"anotaciones_manuales/{nombre_sin_ext}_manual.json"
                if os.path.exists(ruta_anotaciones):
                    tiene_anotaciones_guardadas = True
                    log("✓ Esta imagen tiene anotaciones manuales guardadas - aumentando sensibilidad")
            except:
                pass
            
            # Cargar parámetros aprendidos de anotaciones manuales
            try:
                from sistema_retroalimentacion import cargar_parametros_aprendidos, obtener_parametros_mejorados
                parametros_aprendidos = cargar_parametros_aprendidos()
                if parametros_aprendidos:
                    log("Usando parámetros aprendidos de anotaciones manuales")
                    conf_threshold = parametros_aprendidos.get('conf_threshold', 0.05)
                    iou_threshold = parametros_aprendidos.get('iou_threshold', 0.25)
                    max_det = parametros_aprendidos.get('max_detections', 300)
                    self.min_probabilidad_peligroso = parametros_aprendidos.get('min_probabilidad_peligroso', 5)
                    self.relacion_aspecto_minima = parametros_aprendidos.get('relacion_aspecto_minima', 1.5)
                    
                    # Si esta imagen específica tiene anotaciones guardadas, ser aún más sensible
                    if tiene_anotaciones_guardadas:
                        conf_threshold = max(0.03, conf_threshold - 0.01)  # Reducir umbral aún más
                        iou_threshold = max(0.15, iou_threshold - 0.05)  # NMS menos agresivo
                        log(f"  → Aumentada sensibilidad para imagen con anotaciones guardadas")
                else:
                    # Obtener parámetros mejorados basados en anotaciones actuales
                    parametros = obtener_parametros_mejorados()
                    conf_threshold = parametros['conf_threshold']
                    iou_threshold = parametros['iou_threshold']
                    max_det = parametros['max_detections']
                    self.min_probabilidad_peligroso = parametros['min_probabilidad_peligroso']
                    self.relacion_aspecto_minima = parametros['relacion_aspecto_minima']
                    
                    # Si esta imagen tiene anotaciones guardadas, ser más sensible
                    if tiene_anotaciones_guardadas:
                        conf_threshold = max(0.03, conf_threshold - 0.01)
                        iou_threshold = max(0.15, iou_threshold - 0.05)
            except Exception as e:
                log(f"No se pudieron cargar parámetros aprendidos: {e}", "INFO")
                # Parámetros por defecto
                conf_threshold = 0.05
                iou_threshold = 0.25
                max_det = 300
                self.min_probabilidad_peligroso = 5
                self.relacion_aspecto_minima = 1.5
                
                # Si esta imagen tiene anotaciones guardadas, ser más sensible
                if tiene_anotaciones_guardadas:
                    conf_threshold = 0.03
                    iou_threshold = 0.2
            
            log(f"Parámetros: conf={conf_threshold}, iou={iou_threshold}, max_det={max_det}")
            
            # Usar parámetros aprendidos o mejorados
            results = self.model(ruta_imagen, conf=conf_threshold, iou=iou_threshold, max_det=max_det, agnostic_nms=False)
            
            # Procesar resultados
            todos_objetos = []
            objetos_peligrosos = []
            
            # Procesar resultados de YOLOv8 primero
            for result in results:
                boxes = result.boxes
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = float(box.conf[0].cpu().numpy())
                    class_id = int(box.cls[0].cpu().numpy())
                    class_name = self.model.names[class_id]
                    
                    # Convertir probabilidad a porcentaje
                    probabilidad = confidence * 100
                    
                    # Determinar categoría según el nombre de la clase
                    nombre_lower = class_name.lower()
                    if 'gun' in nombre_lower or 'pistol' in nombre_lower or 'rifle' in nombre_lower or 'weapon' in nombre_lower or 'firearm' in nombre_lower:
                        categoria = 'arma'
                    elif 'knife' in nombre_lower or 'blade' in nombre_lower:
                        categoria = 'arma blanca'
                    elif 'bottle' in nombre_lower or 'liquid' in nombre_lower or 'container' in nombre_lower:
                        categoria = 'líquido'
                    else:
                        categoria = 'revisar'
                    
                    info_objeto = {
                        'nombre': class_name,
                        'coordenadas': [int(x1), int(y1), int(x2), int(y2)],
                        'probabilidad': probabilidad,
                        'categoria': categoria
                    }
                    
                    todos_objetos.append(info_objeto)
                    
                    # Detección adicional por forma para rifles y cuchillos
                    # Calcular relación de aspecto del bounding box
                    ancho = x2 - x1
                    alto = y2 - y1
                    if ancho > 0 and alto > 0:
                        relacion_aspecto = max(ancho, alto) / min(ancho, alto)
                        area = ancho * alto
                        
                        # Objetos largos pueden ser rifles o cuchillos
                        # Usar umbral aprendido de anotaciones manuales
                        umbral_relacion = getattr(self, 'relacion_aspecto_minima', 1.5)
                        umbral_prob = getattr(self, 'min_probabilidad_peligroso', 3)
                        
                        if relacion_aspecto > umbral_relacion and probabilidad > umbral_prob:
                            # Verificar si no es un objeto seguro conocido
                            objetos_seguros = ['person', 'backpack', 'suitcase', 'handbag', 'laptop', 'phone', 'cell phone']
                            if not any(seguro in nombre_lower for seguro in objetos_seguros):
                                # Puede ser rifle o cuchillo (diferentes formas)
                                if relacion_aspecto > 3.5:  # Muy largo = probable rifle
                                    categoria = 'arma'
                                    log(f"  ⚠️ OBJETO LARGO detectado (posible rifle): {class_name} - relacion: {relacion_aspecto:.1f}", "ALERTA")
                                elif relacion_aspecto > 1.5:  # Largo o mediano = posible cuchillo (incluye curvaturas)
                                    # Cuchillos pueden tener diferentes formas: rectos, curvos, etc.
                                    if categoria != 'arma':
                                        categoria = 'arma blanca'
                                    log(f"  ⚠️ OBJETO ALARGADO detectado (posible cuchillo/arma blanca): {class_name} - relacion: {relacion_aspecto:.1f}", "ALERTA")
                                
                                info_objeto['categoria'] = categoria
                                # Aumentar probabilidad si es largo (para cuchillos con diferentes formas)
                                if relacion_aspecto > 1.5:
                                    # Aumentar más si es muy largo (rifles)
                                    if relacion_aspecto > 3.0:
                                        info_objeto['probabilidad'] = max(probabilidad, 25.0)
                                    else:
                                        # Para cuchillos, aumentar menos pero asegurar detección
                                        info_objeto['probabilidad'] = max(probabilidad, 12.0)
                    
                    # Marcar si es peligroso o necesita revisión
                    es_peligroso = categoria in ['arma', 'arma blanca', 'líquido']
                    necesita_revision = False
                    
                    # Si es peligroso pero tiene baja confianza, marcarlo para revisión
                    if es_peligroso:
                        if probabilidad > 20:
                            objetos_peligrosos.append(info_objeto)
                            log(f"  ⚠️ {categoria.upper()} detectado: {class_name} ({probabilidad:.1f}%)", "ALERTA")
                        elif probabilidad > getattr(self, 'min_probabilidad_peligroso', 5):
                            # Baja confianza pero puede ser peligroso - marcar para revisión
                            info_objeto['necesita_revision'] = True
                            objetos_peligrosos.append(info_objeto)
                            log(f"  ⚠️ {categoria.upper()} detectado (BAJA CONFIANZA - REVISAR): {class_name} ({probabilidad:.1f}%)", "ALERTA")
                        elif relacion_aspecto > getattr(self, 'relacion_aspecto_minima', 1.5):
                            # Objeto alargado con baja confianza - puede ser cuchillo (diferentes formas)
                            info_objeto['necesita_revision'] = True
                            info_objeto['detectado_por_forma'] = True
                            # Si es alargado y no es rifle, probablemente es cuchillo
                            if relacion_aspecto < 3.5:
                                if categoria != 'arma':
                                    categoria = 'arma blanca'
                                    info_objeto['categoria'] = categoria
                            objetos_peligrosos.append(info_objeto)
                            log(f"  ⚠️ OBJETO ALARGADO detectado (posible {categoria} - REVISAR): {class_name} ({probabilidad:.1f}%) - relacion: {relacion_aspecto:.1f}", "ALERTA")
                        elif probabilidad > 3 and es_peligroso:
                            # Muy baja confianza pero es categoría peligrosa - incluir de todas formas
                            info_objeto['necesita_revision'] = True
                            info_objeto['detectado_por_forma'] = True
                            objetos_peligrosos.append(info_objeto)
                            log(f"  ⚠️ {categoria.upper()} detectado (MUY BAJA CONFIANZA - REVISAR): {class_name} ({probabilidad:.1f}%)", "ALERTA")
            
            log(f"Total objetos detectados por YOLOv8: {len(todos_objetos)}")
            log(f"Objetos peligrosos de YOLOv8: {len(objetos_peligrosos)}")
            
            # También usar YOLOv3 como complemento para detectar objetos que YOLOv8 puede perder
            # (cuchillos, rifles, botellas)
            try:
                from detector import DetectorObjetosPeligrosos
                log("Buscando objetos adicionales con YOLOv3 (cuchillos, rifles, botellas)...")
                detector_yolo3 = DetectorObjetosPeligrosos()
                resultados_yolo3 = detector_yolo3.detectar_objetos(
                    ruta_imagen, 
                    imagen_salida=None, 
                    mostrar_todo=True, 
                    preprocesar=False
                )
                
                # Agregar objetos detectados por YOLOv3 que YOLOv8 no detectó
                if isinstance(resultados_yolo3, dict):
                    objetos_yolo3 = resultados_yolo3.get('todos_objetos', [])
                    objetos_yolo3_keys = set()
                    
                    # Crear set de objetos ya detectados por YOLOv8 (para evitar duplicados)
                    for obj_y8 in todos_objetos:
                        coords_y8 = tuple(obj_y8['coordenadas'])
                        objetos_yolo3_keys.add(coords_y8)
                    
                    objetos_agregados = 0
                    for obj in objetos_yolo3:
                        nombre_lower = obj['nombre'].lower()
                        coords_obj = tuple(obj['coordenadas'])
                        
                        # Verificar si no está ya detectado por YOLOv8
                        ya_detectado = False
                        for coords_y8 in objetos_yolo3_keys:
                            # Calcular IoU para ver si se superponen mucho
                            if self._calcular_iou_simple(coords_obj, coords_y8) > 0.5:
                                ya_detectado = True
                                break
                        
                        # Agregar si no está duplicado y es relevante
                        if not ya_detectado:
                            # Buscar cuchillos, rifles, botellas, armas
                            es_relevante = (
                                'knife' in nombre_lower or 
                                'rifle' in nombre_lower or 
                                'gun' in nombre_lower or
                                'weapon' in nombre_lower or
                                'bottle' in nombre_lower or 
                                'liquid' in nombre_lower or
                                'scissors' in nombre_lower or
                                'blade' in nombre_lower
                            )
                            
                            # También verificar por forma si no se detectó por nombre
                            if not es_relevante:
                                coords_obj_list = list(coords_obj)
                                ancho_obj = coords_obj_list[2] - coords_obj_list[0]
                                alto_obj = coords_obj_list[3] - coords_obj_list[1]
                                if ancho_obj > 0 and alto_obj > 0:
                                    relacion_obj = max(ancho_obj, alto_obj) / min(ancho_obj, alto_obj)
                                    # Objetos alargados pueden ser cuchillos (diferentes formas)
                                    # También objetos pequeños pueden ser pistolas pequeñas
                                    if relacion_obj > 1.5 and relacion_obj < 4.0:  # Rango ampliado para cuchillos
                                        # Verificar que no sea un objeto seguro
                                        objetos_seguros = ['person', 'backpack', 'suitcase', 'handbag', 'laptop']
                                        if not any(seguro in nombre_lower for seguro in objetos_seguros):
                                            es_relevante = True
                                            # Determinar si es cuchillo o pistola pequeña
                                            if relacion_obj > 2.0:
                                                obj['categoria'] = 'arma blanca'
                                            else:
                                                # Objeto pequeño puede ser pistola pequeña
                                                obj['categoria'] = 'arma'
                                            obj['detectado_por_forma'] = True
                                            # Aumentar probabilidad mínima para objetos con forma de arma
                                            obj['probabilidad'] = max(obj['probabilidad'], 10.0)
                                            log(f"  ⚠️ OBJETO CON FORMA DE {obj['categoria'].upper()} detectado: {obj['nombre']} - relacion: {relacion_obj:.1f}", "ALERTA")
                            
                            if es_relevante:
                                # Ajustar categoría si no está definida
                                if 'categoria' not in obj or not obj['categoria']:
                                    if 'knife' in nombre_lower or 'scissors' in nombre_lower or 'blade' in nombre_lower:
                                        obj['categoria'] = 'arma blanca'
                                    elif 'rifle' in nombre_lower or 'gun' in nombre_lower or 'weapon' in nombre_lower:
                                        obj['categoria'] = 'arma'
                                    elif 'bottle' in nombre_lower or 'liquid' in nombre_lower:
                                        obj['categoria'] = 'líquido'
                                
                                todos_objetos.append(obj)
                                # Marcar si necesita revisión (baja confianza)
                                if obj['probabilidad'] < 20:
                                    obj['necesita_revision'] = True
                                
                                umbral_min = getattr(self, 'min_probabilidad_peligroso', 5)
                                if obj['probabilidad'] > umbral_min:  # Umbral aprendido de anotaciones manuales
                                    objetos_peligrosos.append(obj)
                                    objetos_agregados += 1
                                    if obj.get('necesita_revision') or obj.get('detectado_por_forma'):
                                        log(f"  ⚠️ {obj.get('categoria', 'OBJETO').upper()} detectado (YOLOv3 - REVISAR): {obj['nombre']} ({obj['probabilidad']:.1f}%)", "ALERTA")
                                    else:
                                        log(f"  ⚠️ {obj.get('categoria', 'OBJETO').upper()} detectado (YOLOv3): {obj['nombre']} ({obj['probabilidad']:.1f}%)", "ALERTA")
                    
                    if objetos_agregados > 0:
                        log(f"Agregados {objetos_agregados} objetos adicionales de YOLOv3")
            except Exception as e:
                log(f"No se pudo usar YOLOv3 como complemento: {e}", "INFO")
            
            # Cargar y agregar anotaciones manuales si existen para esta imagen
            # Esto permite que el sistema "recuerde" objetos marcados manualmente
            anotaciones_manuales_cargadas = []
            try:
                nombre_imagen = os.path.basename(ruta_imagen)
                nombre_sin_ext = os.path.splitext(nombre_imagen)[0]
                
                # Buscar archivo de anotaciones manuales para esta imagen
                ruta_anotaciones = f"anotaciones_manuales/{nombre_sin_ext}_manual.json"
                
                if os.path.exists(ruta_anotaciones):
                    with open(ruta_anotaciones, 'r', encoding='utf-8') as f:
                        datos_manual = json.load(f)
                        anotaciones_manuales_cargadas = datos_manual.get('anotaciones', [])
                        
                        if anotaciones_manuales_cargadas:
                            log(f"✓ Cargadas {len(anotaciones_manuales_cargadas)} anotaciones manuales guardadas para esta imagen")
                            
                            # Verificar que no estén ya detectadas (evitar duplicados)
                            objetos_ya_detectados = set()
                            for obj in todos_objetos:
                                coords = tuple(obj['coordenadas'])
                                objetos_ya_detectados.add(coords)
                            
                            anotaciones_agregadas = 0
                            for anotacion in anotaciones_manuales_cargadas:
                                coords_anot = tuple(anotacion['coordenadas'])
                                
                                # Verificar si ya está detectado (con tolerancia de IoU)
                                ya_detectado = False
                                for coords_det in objetos_ya_detectados:
                                    iou = self._calcular_iou_simple(list(coords_anot), list(coords_det))
                                    if iou > 0.5:  # Si hay más de 50% de superposición, ya está detectado
                                        ya_detectado = True
                                        break
                                
                                if not ya_detectado:
                                    # Marcar como anotación manual guardada
                                    anotacion['marcado_manual_guardado'] = True
                                    anotacion['probabilidad'] = 100.0  # 100% porque fue marcado manualmente
                                    objetos_peligrosos.append(anotacion)
                                    todos_objetos.append(anotacion)
                                    anotaciones_agregadas += 1
                                    log(f"  ✓ Objeto recordado: {anotacion['categoria']} ({anotacion['coordenadas']})")
                            
                            if anotaciones_agregadas > 0:
                                log(f"✓ Agregados {anotaciones_agregadas} objetos de anotaciones manuales guardadas")
                            else:
                                log("  ℹ Todos los objetos de anotaciones manuales ya estaban detectados")
                else:
                    # También buscar por nombre completo (sin espacios)
                    nombre_limpio = nombre_sin_ext.replace(' ', '_').replace('(', '').replace(')', '')
                    ruta_anotaciones_alt = f"anotaciones_manuales/{nombre_limpio}_manual.json"
                    if os.path.exists(ruta_anotaciones_alt):
                        with open(ruta_anotaciones_alt, 'r', encoding='utf-8') as f:
                            datos_manual = json.load(f)
                            anotaciones_manuales_cargadas = datos_manual.get('anotaciones', [])
                            if anotaciones_manuales_cargadas:
                                log(f"✓ Cargadas {len(anotaciones_manuales_cargadas)} anotaciones manuales (nombre alternativo)")
                                for anotacion in anotaciones_manuales_cargadas:
                                    anotacion['marcado_manual_guardado'] = True
                                    anotacion['probabilidad'] = 100.0
                                    objetos_peligrosos.append(anotacion)
                                    todos_objetos.append(anotacion)
            except Exception as e:
                log(f"No se pudieron cargar anotaciones manuales: {e}", "INFO")
            
            log(f"Total objetos detectados (YOLOv8 + YOLOv3 + Manual): {len(todos_objetos)}")
            log(f"Total objetos peligrosos: {len(objetos_peligrosos)}")
            
            # Dibujar detecciones si se solicita
            if imagen_salida:
                self._dibujar_detecciones(ruta_imagen, imagen_salida, 
                                         todos_objetos if mostrar_todo else objetos_peligrosos,
                                         objetos_peligrosos)
            
            # Retornar en formato compatible con main.py
            resultado = {
                'objetos_peligrosos': objetos_peligrosos,
                'todos_objetos': todos_objetos,
                'total_peligrosos': len(objetos_peligrosos),
                'total_detectados': len(todos_objetos)
            }
            
            return resultado
            
        except Exception as e:
            log(f"ERROR durante deteccion: {str(e)}", "ERROR")
            import traceback
            log(f"Traceback: {traceback.format_exc()}", "ERROR")
            return {
                'objetos_peligrosos': [],
                'todos_objetos': [],
                'total_peligrosos': 0,
                'total_detectados': 0
            }
    
    def _dibujar_detecciones(self, imagen_entrada, imagen_salida, objetos, objetos_peligrosos=None):
        """Dibuja las detecciones en la imagen con bounding boxes mejorados"""
        try:
            imagen = cv2.imread(imagen_entrada)
            if imagen is None:
                log(f"Error: No se pudo cargar {imagen_entrada}", "ERROR")
                return
            
            color_peligroso = (0, 0, 255)  # Rojo BGR para objetos peligrosos (alta confianza)
            color_liquido = (0, 165, 255)  # Naranja para líquidos (alta confianza)
            color_revision = (255, 0, 0)  # Azul BGR para objetos que necesitan revisión (baja confianza)
            color_otro = (0, 150, 255)  # Azul claro para otros
            
            if objetos_peligrosos is None:
                objetos_peligrosos = []
            
            peligrosos_keys = set()
            for obj_p in objetos_peligrosos:
                coords = tuple(obj_p['coordenadas'])
                peligrosos_keys.add(coords)
            
            # Eliminar duplicados basados en superposición de bounding boxes
            objetos_unicos = self._eliminar_duplicados(objetos)
            
            for obj in objetos_unicos:
                coords = obj['coordenadas']
                nombre = obj['nombre']
                prob = obj['probabilidad']
                categoria = obj.get('categoria', 'revisar')
                
                # Asegurar que las coordenadas estén dentro de la imagen
                h, w = imagen.shape[:2]
                x1 = max(0, min(coords[0], w))
                y1 = max(0, min(coords[1], h))
                x2 = max(0, min(coords[2], w))
                y2 = max(0, min(coords[3], h))
                
                # Determinar color según categoría y confianza
                es_peligroso = tuple(coords) in peligrosos_keys
                necesita_revision = obj.get('necesita_revision', False) or obj.get('detectado_por_forma', False)
                es_manual_guardado = obj.get('marcado_manual_guardado', False)
                
                if categoria == 'líquido':
                    if necesita_revision:
                        color = color_revision  # Azul para líquidos con baja confianza
                    else:
                        color = color_liquido  # Naranja para líquidos con alta confianza
                    grosor = 4
                elif es_peligroso:
                    if es_manual_guardado:
                        # Anotación manual guardada - usar color verde para indicar que fue aprendida
                        color = (0, 255, 0)  # Verde BGR para objetos aprendidos
                        grosor = 5
                    elif necesita_revision or prob < 20:
                        color = color_revision  # Azul para armas con baja confianza o detectadas por forma
                        grosor = 3
                    else:
                        color = color_peligroso  # Rojo para armas con alta confianza
                        grosor = 4
                else:
                    color = color_otro
                    grosor = 2
                
                # Dibujar rectángulo más grueso para mejor visibilidad
                cv2.rectangle(imagen, 
                            (x1, y1), 
                            (x2, y2), 
                            color, grosor)
                
                # Texto con categoría y indicador de revisión
                texto = f"{nombre} {prob:.1f}%"
                if categoria and categoria != 'revisar':
                    texto = f"{categoria.upper()}: {texto}"
                if es_manual_guardado:
                    texto += " [APRENDIDO]"
                elif necesita_revision:
                    texto += " [REVISAR]"
                
                (text_width, text_height), baseline = cv2.getTextSize(
                    texto, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2
                )
                
                # Fondo para texto (más grande para mejor legibilidad)
                cv2.rectangle(imagen,
                            (x1, y1 - text_height - 15),
                            (x1 + text_width + 10, y1),
                            color, -1)
                
                # Texto blanco
                cv2.putText(imagen, texto,
                          (x1 + 5, y1 - 8),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                          (255, 255, 255), 2)
            
            cv2.imwrite(imagen_salida, imagen)
            log(f"Imagen guardada: {imagen_salida}")
            
        except Exception as e:
            log(f"Error al dibujar detecciones: {e}", "ERROR")
    
    def _eliminar_duplicados(self, objetos, umbral_iou=0.7):
        """Elimina detecciones duplicadas basadas en IoU"""
        if len(objetos) <= 1:
            return objetos
        
        def calcular_iou(box1, box2):
            """Calcula Intersection over Union entre dos bounding boxes"""
            x1_1, y1_1, x2_1, y2_1 = box1
            x1_2, y1_2, x2_2, y2_2 = box2
            
            # Calcular intersección
            x1_i = max(x1_1, x1_2)
            y1_i = max(y1_1, y1_2)
            x2_i = min(x2_1, x2_2)
            y2_i = min(y2_1, y2_2)
            
            if x2_i < x1_i or y2_i < y1_i:
                return 0.0
            
            area_interseccion = (x2_i - x1_i) * (y2_i - y1_i)
            area_box1 = (x2_1 - x1_1) * (y2_1 - y1_1)
            area_box2 = (x2_2 - x1_2) * (y2_2 - y1_2)
            area_union = area_box1 + area_box2 - area_interseccion
            
            if area_union == 0:
                return 0.0
            
            return area_interseccion / area_union
        
        objetos_unicos = []
        objetos_usados = set()
        
        for i, obj1 in enumerate(objetos):
            if i in objetos_usados:
                continue
            
            es_duplicado = False
            coords1 = obj1['coordenadas']
            
            # Comparar con objetos ya agregados
            for j, obj2 in enumerate(objetos_unicos):
                coords2 = obj2['coordenadas']
                iou = calcular_iou(coords1, coords2)
                
                # Si se superponen mucho y son de la misma clase
                if iou > umbral_iou and obj1['nombre'] == obj2['nombre']:
                    # Mantener el de mayor probabilidad
                    if obj1['probabilidad'] > obj2['probabilidad']:
                        objetos_unicos[j] = obj1
                    es_duplicado = True
                    break
            
            if not es_duplicado:
                objetos_unicos.append(obj1)
                objetos_usados.add(i)
        
        return objetos_unicos
    
    def _calcular_iou_simple(self, box1, box2):
        """Calcula IoU simple entre dos bounding boxes (tuplas)"""
        if isinstance(box1, tuple):
            x1_1, y1_1, x2_1, y2_1 = box1
        else:
            x1_1, y1_1, x2_1, y2_1 = box1
        
        if isinstance(box2, tuple):
            x1_2, y1_2, x2_2, y2_2 = box2
        else:
            x1_2, y1_2, x2_2, y2_2 = box2
        
        # Calcular intersección
        x1_i = max(x1_1, x1_2)
        y1_i = max(y1_1, y1_2)
        x2_i = min(x2_1, x2_2)
        y2_i = min(y2_1, y2_2)
        
        if x2_i < x1_i or y2_i < y1_i:
            return 0.0
        
        area_interseccion = (x2_i - x1_i) * (y2_i - y1_i)
        area_box1 = (x2_1 - x1_1) * (y2_1 - y1_1)
        area_box2 = (x2_2 - x1_2) * (y2_2 - y1_2)
        area_union = area_box1 + area_box2 - area_interseccion
        
        if area_union == 0:
            return 0.0
        
        return area_interseccion / area_union

