"""
Script para entrenar modelo personalizado de detección de objetos peligrosos
en imágenes de rayos X usando el dataset de Kaggle convertido a COCO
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
    """Verifica que el dataset esté listo para entrenamiento"""
    log("Verificando dataset...")
    
    train_dir = "training/datasets/train"
    val_dir = "training/datasets/validation"
    
    # Verificar estructura
    if not os.path.exists(train_dir):
        log("❌ No se encuentra training/datasets/train", "ERROR")
        return False
    
    if not os.path.exists(val_dir):
        log("❌ No se encuentra training/datasets/validation", "ERROR")
        return False
    
    # Verificar archivos
    train_images = os.path.join(train_dir, "images")
    train_annotations = os.path.join(train_dir, "annotations.json")
    val_images = os.path.join(val_dir, "images")
    val_annotations = os.path.join(val_dir, "annotations.json")
    
    if not os.path.exists(train_images):
        log("❌ No se encuentra training/datasets/train/images", "ERROR")
        return False
    
    if not os.path.exists(train_annotations):
        log("❌ No se encuentra training/datasets/train/annotations.json", "ERROR")
        log("💡 Ejecuta primero: python convertir_yolo_a_coco.py", "INFO")
        return False
    
    if not os.path.exists(val_images):
        log("❌ No se encuentra training/datasets/validation/images", "ERROR")
        return False
    
    if not os.path.exists(val_annotations):
        log("❌ No se encuentra training/datasets/validation/annotations.json", "ERROR")
        log("💡 Ejecuta primero: python convertir_yolo_a_coco.py", "INFO")
        return False
    
    # Contar imágenes
    import glob
    train_count = len(glob.glob(os.path.join(train_images, "*.jpg")))
    val_count = len(glob.glob(os.path.join(val_images, "*.jpg")))
    
    log(f"✓ Dataset verificado:")
    log(f"  - Imágenes de entrenamiento: {train_count}")
    log(f"  - Imágenes de validación: {val_count}")
    
    return True

def verificar_modelo_base():
    """Verifica que el modelo base YOLOv3 esté disponible"""
    modelo_path = "models/yolov3.pt"
    
    if not os.path.exists(modelo_path):
        log("❌ No se encuentra el modelo base yolov3.pt", "ERROR")
        log("💡 El modelo se descargará automáticamente durante el entrenamiento", "INFO")
        return False
    
    tamaño = os.path.getsize(modelo_path) / (1024 * 1024)
    log(f"✓ Modelo base encontrado: {modelo_path} ({tamaño:.2f} MB)")
    return True

def entrenar_modelo():
    """Entrena el modelo personalizado"""
    log("="*60)
    log("INICIANDO ENTRENAMIENTO DE MODELO PERSONALIZADO")
    log("="*60)
    
    # Verificar dataset
    if not verificar_dataset():
        return False
    
    # Verificar modelo base
    verificar_modelo_base()
    
    # Configuración
    log("\n📋 Configuración de entrenamiento:")
    log("  - Modelo: YOLOv3")
    log("  - Dataset: X-ray Baggage Detection")
    log("  - Clases: gun, knife, bottle, scissors, laptop")
    
    # Nombres de las clases (debe coincidir con el dataset COCO)
    object_names = ["gun", "knife", "bottle", "scissors", "laptop"]
    
    try:
        # Inicializar entrenador
        log("\n🔧 Inicializando entrenador...")
        trainer = DetectionModelTrainer()
        trainer.setModelTypeAsYOLOv3()
        trainer.setDataDirectory(data_directory="training/datasets")
        
        # Configurar entrenamiento
        log("⚙️ Configurando parámetros de entrenamiento...")
        
        # Verificar si el modelo base existe
        modelo_base = "models/yolov3.pt"
        if not os.path.exists(modelo_base):
            log("⚠️ Modelo base no encontrado, se usará entrenamiento desde cero", "WARNING")
            train_from_pretrained = None
        else:
            train_from_pretrained = modelo_base
        
        trainer.setTrainConfig(
            object_names_array=object_names,
            batch_size=8,  # Ajustar según GPU/RAM
            num_experiments=50,  # Número de épocas
            train_from_pretrained_model=train_from_pretrained
        )
        
        log("\n🚀 Iniciando entrenamiento...")
        log("⚠️ Esto puede tardar varias horas dependiendo de tu hardware")
        log("⚠️ Asegúrate de tener suficiente espacio en disco")
        log("\nPresiona Ctrl+C para cancelar")
        
        # Entrenar
        trainer.trainModel()
        
        log("\n" + "="*60)
        log("✓ ENTRENAMIENTO COMPLETADO")
        log("="*60)
        log("\n📁 Modelo guardado en: training/models")
        log("\n💡 Para usar el modelo entrenado, actualiza detector.py")
        
        return True
        
    except KeyboardInterrupt:
        log("\n⚠️ Entrenamiento cancelado por el usuario", "WARNING")
        return False
    except Exception as e:
        log(f"❌ Error durante el entrenamiento: {str(e)}", "ERROR")
        import traceback
        log(f"Traceback: {traceback.format_exc()}", "ERROR")
        return False

def main():
    """Función principal"""
    log("="*60)
    log("ENTRENAMIENTO DE MODELO PARA DETECCIÓN EN RAYOS X")
    log("="*60)
    
    # Verificar que ImageAI está instalado
    try:
        import imageai
        log(f"✓ ImageAI instalado")
    except ImportError:
        log("❌ ImageAI no está instalado", "ERROR")
        log("💡 Ejecuta: pip install imageai", "INFO")
        return
    
    # Ejecutar entrenamiento
    if entrenar_modelo():
        log("\n✅ Entrenamiento completado exitosamente")
        log("\n📝 Próximos pasos:")
        log("  1. El modelo se guardó en training/models/")
        log("  2. Actualiza detector.py para usar el modelo personalizado")
        log("  3. Prueba el modelo con: python main.py")
    else:
        log("\n❌ El entrenamiento no se completó")
        log("\n💡 Revisa los errores arriba y vuelve a intentar")

if __name__ == "__main__":
    main()




