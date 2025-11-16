"""
Script para usar el modelo preentrenado de Hugging Face
Hadi959/weapon-detection-yolov8

Este modelo está específicamente entrenado para detección de armas
y puede ser una mejor alternativa que entrenar desde cero.
"""

import os
import sys

def log(mensaje, nivel="INFO"):
    """Función de logging"""
    from datetime import datetime
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", flush=True)

def instalar_ultralytics():
    """Instala Ultralytics (necesario para YOLOv8)"""
    log("Instalando Ultralytics (YOLOv8)...")
    try:
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "ultralytics", "-q"])
        log("✓ Ultralytics instalado")
        return True
    except Exception as e:
        log(f"Error al instalar Ultralytics: {e}", "ERROR")
        return False

def descargar_modelo_huggingface():
    """Descarga el modelo desde Hugging Face"""
    log("="*60)
    log("DESCARGANDO MODELO DE HUGGING FACE")
    log("="*60)
    log("Modelo: Hadi959/weapon-detection-yolov8")
    log("Especifico para deteccion de armas")
    log("="*60)
    
    try:
        from huggingface_hub import hf_hub_download
        log("Instalando huggingface_hub...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "huggingface_hub", "-q"])
        
        log("Descargando modelo desde Hugging Face...")
        # Descargar el modelo
        modelo_path = hf_hub_download(
            repo_id="Hadi959/weapon-detection-yolov8",
            filename="best.pt",  # Archivo del modelo entrenado
            local_dir="./models_huggingface",
            local_dir_use_symlinks=False
        )
        
        log(f"✓ Modelo descargado: {modelo_path}")
        return modelo_path
        
    except Exception as e:
        log(f"Error al descargar modelo: {e}", "ERROR")
        log("Intentando metodo alternativo...", "INFO")
        
        # Método alternativo: usar git lfs o descarga directa
        try:
            import subprocess
            log("Clonando repositorio con git...")
            if not os.path.exists("models_huggingface"):
                os.makedirs("models_huggingface")
            
            # Intentar clonar
            subprocess.run([
                "git", "clone", 
                "https://huggingface.co/Hadi959/weapon-detection-yolov8",
                "models_huggingface/weapon-detection-yolov8"
            ], check=False)
            
            modelo_path = "models_huggingface/weapon-detection-yolov8/best.pt"
            if os.path.exists(modelo_path):
                log(f"✓ Modelo encontrado: {modelo_path}")
                return modelo_path
            else:
                log("Modelo no encontrado en la ubicacion esperada", "ERROR")
                return None
                
        except Exception as e2:
            log(f"Error en metodo alternativo: {e2}", "ERROR")
            return None

def usar_modelo_yolov8(ruta_imagen):
    """
    Usa el modelo YOLOv8 para detectar armas en una imagen
    
    Args:
        ruta_imagen: Ruta a la imagen a procesar
    
    Returns:
        Resultados de la detección
    """
    try:
        from ultralytics import YOLO
        
        # Ruta al modelo
        modelo_path = "models_huggingface/weapon-detection-yolov8/best.pt"
        
        # Verificar si existe, si no, descargar
        if not os.path.exists(modelo_path):
            log("Modelo no encontrado, descargando...")
            modelo_path = descargar_modelo_huggingface()
            if modelo_path is None:
                log("No se pudo descargar el modelo", "ERROR")
                return None
        
        log(f"Cargando modelo: {modelo_path}")
        model = YOLO(modelo_path)
        
        log("Ejecutando deteccion...")
        results = model(ruta_imagen)
        
        # Procesar resultados
        detecciones = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Obtener información del bounding box
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                confidence = box.conf[0].cpu().numpy()
                class_id = int(box.cls[0].cpu().numpy())
                class_name = model.names[class_id]
                
                detecciones.append({
                    'nombre': class_name,
                    'coordenadas': [int(x1), int(y1), int(x2), int(y2)],
                    'probabilidad': float(confidence) * 100,
                    'categoria': 'arma' if 'weapon' in class_name.lower() or 'gun' in class_name.lower() else 'revisar'
                })
        
        log(f"Detectados {len(detecciones)} objetos")
        return detecciones
        
    except ImportError:
        log("Ultralytics no instalado. Instalando...", "INFO")
        if instalar_ultralytics():
            return usar_modelo_yolov8(ruta_imagen)
        else:
            return None
    except Exception as e:
        log(f"Error al usar modelo: {e}", "ERROR")
        import traceback
        log(f"Traceback: {traceback.format_exc()}", "ERROR")
        return None

def main():
    """Función principal"""
    log("="*60)
    log("USANDO MODELO PRETRENADO DE HUGGING FACE")
    log("="*60)
    log("Modelo: Hadi959/weapon-detection-yolov8")
    log("Ventajas:")
    log("  - Ya entrenado especificamente para armas")
    log("  - YOLOv8 (mas moderno que YOLOv3)")
    log("  - No requiere entrenamiento")
    log("="*60)
    
    # Verificar/instalar dependencias
    try:
        from ultralytics import YOLO
        log("✓ Ultralytics ya instalado")
    except ImportError:
        log("Instalando dependencias...")
        instalar_ultralytics()
    
    # Descargar modelo si no existe
    modelo_path = "models_huggingface/weapon-detection-yolov8/best.pt"
    if not os.path.exists(modelo_path):
        log("Modelo no encontrado localmente")
        descargar_modelo_huggingface()
    
    log("\nModelo listo para usar")
    log("\nPara usar en tu aplicacion:")
    log("1. Integra la funcion usar_modelo_yolov8() en detector.py")
    log("2. O crea un nuevo detector que use este modelo")
    log("\nEjemplo de uso:")
    log("  resultados = usar_modelo_yolov8('imagen.jpg')")

if __name__ == "__main__":
    main()




