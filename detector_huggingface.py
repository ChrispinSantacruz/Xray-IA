"""
Detector usando el modelo preentrenado de Hugging Face
Hadi959/weapon-detection-yolov8

Integración con el sistema existente
"""

import os
import cv2
from datetime import datetime

def log(mensaje, nivel="INFO"):
    """Función de logging"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", flush=True)

class DetectorHuggingFace:
    """
    Detector usando modelo YOLOv8 de Hugging Face
    Específico para detección de armas
    """
    
    def __init__(self):
        """Inicializa el detector con modelo de Hugging Face"""
        log("="*60)
        log("INICIANDO DETECTOR HUGGING FACE")
        log("="*60)
        
        try:
            # Verificar/instalar Ultralytics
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
            
            # Ruta al modelo
            modelo_path = "models_huggingface/weapon-detection-yolov8/best.pt"
            
            # Si no existe, intentar descargar
            if not os.path.exists(modelo_path):
                log("Modelo no encontrado, descargando desde Hugging Face...")
                self._descargar_modelo()
            
            if os.path.exists(modelo_path):
                log(f"Cargando modelo: {os.path.basename(modelo_path)}")
                self.model = YOLO(modelo_path)
                log("✓ Modelo cargado exitosamente")
            else:
                raise FileNotFoundError("No se pudo encontrar o descargar el modelo")
            
            log("="*60)
            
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
            modelo_path = hf_hub_download(
                repo_id="Hadi959/weapon-detection-yolov8",
                filename="best.pt",
                local_dir="./models_huggingface",
                local_dir_use_symlinks=False
            )
            log(f"✓ Modelo descargado: {modelo_path}")
            return modelo_path
            
        except Exception as e:
            log(f"Error al descargar: {e}", "ERROR")
            log("Puedes descargar manualmente desde:", "INFO")
            log("https://huggingface.co/Hadi959/weapon-detection-yolov8", "INFO")
            return None
    
    def detectar_objetos(self, ruta_imagen, imagen_salida=None, mostrar_todo=False):
        """
        Detecta objetos peligrosos en una imagen
        
        Args:
            ruta_imagen: Ruta a la imagen
            imagen_salida: Ruta donde guardar imagen con detecciones
            mostrar_todo: Si True, muestra todos los objetos detectados
        
        Returns:
            Lista de objetos detectados
        """
        log(f"Procesando imagen: {ruta_imagen}")
        
        try:
            # Cargar imagen
            imagen = cv2.imread(ruta_imagen)
            if imagen is None:
                raise ValueError(f"No se pudo cargar la imagen: {ruta_imagen}")
            
            log("Ejecutando deteccion con YOLOv8...")
            results = self.model(ruta_imagen)
            
            # Procesar resultados
            todos_objetos = []
            objetos_peligrosos = []
            
            for result in results:
                boxes = result.boxes
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = float(box.conf[0].cpu().numpy())
                    class_id = int(box.cls[0].cpu().numpy())
                    class_name = self.model.names[class_id]
                    
                    # Convertir probabilidad a porcentaje
                    probabilidad = confidence * 100
                    
                    # Todos los objetos detectados por este modelo son armas/weapons
                    info_objeto = {
                        'nombre': class_name,
                        'coordenadas': [int(x1), int(y1), int(x2), int(y2)],
                        'probabilidad': probabilidad,
                        'categoria': 'arma'
                    }
                    
                    todos_objetos.append(info_objeto)
                    
                    # Si probabilidad > 30%, considerarlo peligroso
                    if probabilidad > 30:
                        objetos_peligrosos.append(info_objeto)
                        log(f"  ⚠️ ARMA detectada: {class_name} ({probabilidad:.1f}%)", "ALERTA")
            
            log(f"Total objetos detectados: {len(todos_objetos)}")
            log(f"Objetos peligrosos: {len(objetos_peligrosos)}")
            
            # Dibujar detecciones si se solicita
            if imagen_salida:
                self._dibujar_detecciones(ruta_imagen, imagen_salida, 
                                         todos_objetos if mostrar_todo else objetos_peligrosos,
                                         objetos_peligrosos)
            
            return objetos_peligrosos if not mostrar_todo else todos_objetos
            
        except Exception as e:
            log(f"ERROR durante deteccion: {str(e)}", "ERROR")
            import traceback
            log(f"Traceback: {traceback.format_exc()}", "ERROR")
            return []
    
    def _dibujar_detecciones(self, imagen_entrada, imagen_salida, objetos, objetos_peligrosos=None):
        """Dibuja las detecciones en la imagen"""
        try:
            imagen = cv2.imread(imagen_entrada)
            if imagen is None:
                log(f"Error: No se pudo cargar {imagen_entrada}", "ERROR")
                return
            
            color_peligroso = (0, 0, 255)  # Rojo para objetos peligrosos
            color_otro = (0, 150, 255)  # Naranja para otros
            
            for obj in objetos:
                coords = obj['coordenadas']
                nombre = obj['nombre']
                prob = obj['probabilidad']
                
                # Determinar color
                es_peligroso = obj in (objetos_peligrosos or [])
                color = color_peligroso if es_peligroso else color_otro
                grosor = 4 if es_peligroso else 2
                
                # Dibujar rectángulo
                cv2.rectangle(imagen, 
                            (coords[0], coords[1]), 
                            (coords[2], coords[3]), 
                            color, grosor)
                
                # Texto
                texto = f"{nombre} {prob:.1f}%"
                (text_width, text_height), baseline = cv2.getTextSize(
                    texto, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                )
                
                # Fondo para texto
                cv2.rectangle(imagen,
                            (coords[0], coords[1] - text_height - 10),
                            (coords[0] + text_width, coords[1]),
                            color, -1)
                
                # Texto
                cv2.putText(imagen, texto,
                          (coords[0], coords[1] - 5),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                          (255, 255, 255), 2)
            
            cv2.imwrite(imagen_salida, imagen)
            log(f"Imagen guardada: {imagen_salida}")
            
        except Exception as e:
            log(f"Error al dibujar detecciones: {e}", "ERROR")




