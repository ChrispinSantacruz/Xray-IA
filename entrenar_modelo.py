"""
Script para entrenar un modelo personalizado de detección de objetos peligrosos
en imágenes de rayos X usando ImageAI

NOTA: Este es un ejemplo básico. Para entrenar un modelo efectivo necesitarás:
1. Un dataset de imágenes de rayos X etiquetadas
2. Configurar las anotaciones en formato COCO o YOLO
3. Ajustar los hiperparámetros según tus necesidades
"""

import os
from imageai.Detection.Custom import DetectionModelTrainer

def entrenar_modelo_personalizado():
    """
    Entrena un modelo personalizado para detectar objetos peligrosos en rayos X
    
    Requisitos:
    - Carpeta 'training/datasets' con subcarpetas 'train' y 'validation'
    - Cada subcarpeta debe contener imágenes y archivos de anotación JSON (formato COCO)
    - Estructura esperada:
        training/
            datasets/
                train/
                    images/
                    annotations.json
                validation/
                    images/
                    annotations.json
    """
    
    # Verificar que existe la estructura de datos
    train_dir = "training/datasets/train"
    val_dir = "training/datasets/validation"
    
    if not os.path.exists(train_dir) or not os.path.exists(val_dir):
        print("⚠️ Error: No se encontró la estructura de datos de entrenamiento")
        print("\nEstructura esperada:")
        print("training/")
        print("  datasets/")
        print("    train/")
        print("      images/")
        print("      annotations.json")
        print("    validation/")
        print("      images/")
        print("      annotations.json")
        print("\nPor favor, organiza tus datos según esta estructura.")
        return
    
    # Inicializar el entrenador
    trainer = DetectionModelTrainer()
    trainer.setModelTypeAsYOLOv3()
    trainer.setDataDirectory(data_directory="training/datasets")
    
    # Configurar hiperparámetros
    trainer.setTrainConfig(
        object_names_array=["arma", "cuchillo", "líquido", "explosivo"],  # Nombres de tus clases
        batch_size=4,  # Ajustar según tu GPU/RAM
        num_experiments=100,  # Número de épocas
        train_from_pretrained_model="models/yolov3.pt"  # Modelo base preentrenado
    )
    
    # Iniciar entrenamiento
    print("Iniciando entrenamiento del modelo personalizado...")
    print("Esto puede tomar varias horas dependiendo de tu hardware y dataset.")
    
    try:
        trainer.trainModel()
        print("✓ Entrenamiento completado")
        print("Modelo guardado en: training/models")
    except Exception as e:
        print(f"✗ Error durante el entrenamiento: {e}")
        print("\nAsegúrate de que:")
        print("1. Las imágenes están en formato JPG o PNG")
        print("2. Los archivos annotations.json están en formato COCO")
        print("3. Tienes suficiente espacio en disco y memoria")
        print("4. El modelo base yolov3.pt está descargado")

def preparar_dataset_ejemplo():
    """
    Crea la estructura de directorios para el dataset de ejemplo
    """
    directorios = [
        "training/datasets/train/images",
        "training/datasets/train",
        "training/datasets/validation/images",
        "training/datasets/validation",
        "training/models"
    ]
    
    for directorio in directorios:
        os.makedirs(directorio, exist_ok=True)
    
    # Crear archivo de ejemplo de anotaciones (formato COCO mínimo)
    ejemplo_anotaciones = {
        "info": {
            "description": "Dataset de objetos peligrosos en rayos X",
            "version": "1.0"
        },
        "licenses": [],
        "images": [],
        "annotations": [],
        "categories": [
            {"id": 1, "name": "arma", "supercategory": "peligroso"},
            {"id": 2, "name": "cuchillo", "supercategory": "peligroso"},
            {"id": 3, "name": "líquido", "supercategory": "restringido"},
            {"id": 4, "name": "explosivo", "supercategory": "peligroso"}
        ]
    }
    
    import json
    
    for split in ["train", "validation"]:
        anotaciones_path = f"training/datasets/{split}/annotations.json"
        with open(anotaciones_path, "w", encoding="utf-8") as f:
            json.dump(ejemplo_anotaciones, f, indent=2, ensure_ascii=False)
    
    print("✓ Estructura de directorios creada")
    print("\nAhora necesitas:")
    print("1. Colocar tus imágenes de entrenamiento en training/datasets/train/images/")
    print("2. Colocar tus imágenes de validación en training/datasets/validation/images/")
    print("3. Crear archivos annotations.json con las anotaciones en formato COCO")
    print("4. Ejecutar entrenar_modelo_personalizado() cuando tengas los datos listos")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "preparar":
        preparar_dataset_ejemplo()
    else:
        print("Script de Entrenamiento de Modelo Personalizado")
        print("=" * 60)
        print("\nOpciones:")
        print("1. Preparar estructura de directorios: python entrenar_modelo.py preparar")
        print("2. Entrenar modelo: python entrenar_modelo.py")
        print("\nNota: Este script requiere un dataset etiquetado de imágenes de rayos X")
        print("      Para más información, consulta la documentación de ImageAI")




