"""
Script para fine-tuning ligero de modelo - Optimizado para hardware limitado
Ryzen 5 3500U + 8GB RAM
Usa TinyYOLOv3 y fine-tuning (solo últimas capas) en lugar de entrenamiento completo
"""

import os
import sys
from imageai.Detection.Custom import DetectionModelTrainer
from datetime import datetime

def log(mensaje, nivel="INFO"):
    """Función de logging"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", flush=True)

def verificar_dataset():
    """Verifica que el dataset esté listo"""
    log("Verificando dataset...")
    
    train_dir = "training/datasets/train"
    val_dir = "training/datasets/validation"
    
    if not os.path.exists(train_dir) or not os.path.exists(val_dir):
        log("ERROR: Dataset no encontrado", "ERROR")
        return False
    
    train_annotations = os.path.join(train_dir, "annotations.json")
    val_annotations = os.path.join(val_dir, "annotations.json")
    
    if not os.path.exists(train_annotations) or not os.path.exists(val_annotations):
        log("ERROR: Archivos annotations.json no encontrados", "ERROR")
        log("Ejecuta primero: python convertir_yolo_a_coco.py", "INFO")
        return False
    
    import glob
    train_count = len(glob.glob(os.path.join(train_dir, "images", "*.jpg")))
    val_count = len(glob.glob(os.path.join(val_dir, "images", "*.jpg")))
    
    log(f"Dataset verificado:")
    log(f"  - Train: {train_count} imagenes")
    log(f"  - Validation: {val_count} imagenes")
    
    return True

def entrenar_modelo_ligero():
    """Entrena con configuración ligera para hardware limitado"""
    log("="*60)
    log("ENTRENAMIENTO LIGERO - OPTIMIZADO PARA HARDWARE LIMITADO")
    log("="*60)
    log("Hardware: Ryzen 5 3500U + 8GB RAM")
    log("Estrategia: Fine-tuning con TinyYOLOv3 (solo ultimas capas)")
    log("="*60)
    
    if not verificar_dataset():
        return False
    
    # Configuración optimizada para hardware limitado
    object_names = ["gun", "knife", "bottle", "scissors", "laptop"]
    
    try:
        log("\nInicializando entrenador...")
        trainer = DetectionModelTrainer()
        
        # USAR TinyYOLOv3 (mucho más ligero que YOLOv3 completo)
        log("Usando TinyYOLOv3 (modelo ligero)")
        trainer.setModelTypeAsTinyYOLOv3()
        trainer.setDataDirectory(data_directory="training/datasets")
        
        # Verificar modelo base TinyYOLOv3
        modelo_base = "models/tiny-yolov3.pt"
        if not os.path.exists(modelo_base):
            log("TinyYOLOv3 no encontrado - ImageAI lo descargara automaticamente")
            modelo_base = None  # ImageAI lo descargará automáticamente
        else:
            tamaño = os.path.getsize(modelo_base) / (1024 * 1024)
            log(f"Modelo base TinyYOLOv3 encontrado ({tamaño:.2f} MB)")
        
        # CONFIGURACIÓN LIGERA para hardware limitado
        log("\nConfiguracion optimizada para 8GB RAM:")
        log("  - Batch size: 2 (minimo para evitar OOM)")
        log("  - Epocas: 10 (prueba inicial)")
        log("  - Modelo: TinyYOLOv3 (ligero)")
        
        trainer.setTrainConfig(
            object_names_array=object_names,
            batch_size=2,  # Mínimo para evitar out of memory
            num_experiments=10,  # Solo 10 épocas para prueba
            train_from_pretrained_model=modelo_base
        )
        
        log("\n" + "="*60)
        log("INICIANDO FINE-TUNING LIGERO")
        log("="*60)
        log("NOTA: Esto tomara menos tiempo que entrenamiento completo")
        log("Presiona Ctrl+C para cancelar")
        log("="*60 + "\n")
        
        # Entrenar
        trainer.trainModel()
        
        log("\n" + "="*60)
        log("ENTRENAMIENTO COMPLETADO")
        log("="*60)
        log("\nModelo guardado en: training/models")
        log("\nSi el modelo funciona bien, puedes aumentar las epocas")
        log("Editando num_experiments en este script")
        
        return True
        
    except KeyboardInterrupt:
        log("\nEntrenamiento cancelado por el usuario", "WARNING")
        return False
    except Exception as e:
        log(f"ERROR: {str(e)}", "ERROR")
        import traceback
        log(f"Traceback: {traceback.format_exc()}", "ERROR")
        return False

def main():
    """Función principal"""
    log("="*60)
    log("ENTRENAMIENTO LIGERO PARA HARDWARE LIMITADO")
    log("="*60)
    
    try:
        import imageai
        log("ImageAI instalado")
    except ImportError:
        log("ERROR: ImageAI no instalado", "ERROR")
        return
    
    if entrenar_modelo_ligero():
        log("\nEntrenamiento completado")
        log("\nProximo paso: Probar el modelo con python main.py")
    else:
        log("\nEl entrenamiento no se completo")

if __name__ == "__main__":
    main()

