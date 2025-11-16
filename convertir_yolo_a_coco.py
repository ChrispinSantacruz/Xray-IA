"""
Script para convertir dataset YOLO a formato COCO para ImageAI
Convierte el dataset de Kaggle (YOLO format) a formato COCO
"""

import os
import json
from pathlib import Path
from PIL import Image
import shutil

# Mapeo de clases YOLO a nombres (basado en dataset de rayos X de Kaggle)
# Dataset: X-ray baggage detection - prohibited_items
# Clases según análisis del dataset:
CLASES_YOLO = {
    0: "gun",           # Arma de fuego (166 detecciones en test)
    1: "knife",         # Cuchillo (193 detecciones)
    2: "bottle",        # Botella/Líquido (118 detecciones)
    3: "scissors",      # Tijeras (203 detecciones)
    4: "laptop"         # Laptop u otro objeto (203 detecciones)
}

# Mapeo inverso para nombres
CLASES_NOMBRES = {v: k for k, v in CLASES_YOLO.items()}

def convertir_yolo_a_coco_bbox(yolo_bbox, img_width, img_height):
    """
    Convierte bbox de YOLO (normalizado, centro) a COCO (absoluto, esquina superior izquierda)
    
    YOLO: [x_center, y_center, width, height] (normalizado 0-1)
    COCO: [x, y, width, height] (absoluto, x,y = esquina superior izquierda)
    """
    x_center, y_center, width, height = yolo_bbox
    
    # Validar valores
    if width <= 0 or height <= 0:
        return None
    
    # Convertir a coordenadas absolutas
    x_center_abs = x_center * img_width
    y_center_abs = y_center * img_height
    width_abs = width * img_width
    height_abs = height * img_height
    
    # Convertir a esquina superior izquierda
    x = x_center_abs - (width_abs / 2)
    y = y_center_abs - (height_abs / 2)
    
    # Asegurar que no salgan de los límites
    x = max(0, x)
    y = max(0, y)
    width_abs = min(width_abs, img_width - x)
    height_abs = min(height_abs, img_height - y)
    
    # Validar que el bbox sea válido
    if width_abs <= 0 or height_abs <= 0:
        return None
    
    return [x, y, width_abs, height_abs]

def procesar_dataset_yolo(ruta_dataset, ruta_salida, split="train"):
    """
    Convierte dataset YOLO a formato COCO
    
    Args:
        ruta_dataset: Ruta al dataset YOLO (archive (3))
        ruta_salida: Ruta donde guardar el dataset COCO
        split: 'train' o 'test'
    """
    print(f"\n{'='*60}")
    print(f"Procesando dataset {split}")
    print(f"{'='*60}")
    
    # Rutas
    ruta_imagenes = os.path.join(ruta_dataset, split, "images")
    ruta_labels = os.path.join(ruta_dataset, split, "labels")
    
    # Crear directorios de salida
    ruta_salida_images = os.path.join(ruta_salida, split, "images")
    os.makedirs(ruta_salida_images, exist_ok=True)
    
    # Estructura COCO
    coco_data = {
        "info": {
            "description": "X-ray Baggage Detection Dataset - Prohibited Items",
            "version": "1.0",
            "year": 2023
        },
        "licenses": [{
            "id": 1,
            "name": "CC BY 4.0",
            "url": "https://creativecommons.org/licenses/by/4.0/"
        }],
        "images": [],
        "annotations": [],
        "categories": []
    }
    
    # Crear categorías
    for class_id, class_name in CLASES_YOLO.items():
        coco_data["categories"].append({
            "id": class_id + 1,  # COCO usa IDs empezando en 1
            "name": class_name,
            "supercategory": "prohibited_item" if class_name in ["gun", "knife", "scissors", "bottle"] else "item"
        })
    
    # Procesar imágenes
    imagen_files = list(Path(ruta_imagenes).glob("*.jpg"))
    print(f"Encontradas {len(imagen_files)} imágenes")
    
    annotation_id = 1
    image_id = 1
    
    for img_path in imagen_files:
        # Cargar imagen para obtener dimensiones
        try:
            img = Image.open(img_path)
            img_width, img_height = img.size
        except Exception as e:
            print(f"Error al cargar {img_path}: {e}")
            continue
        
        # Copiar imagen a destino
        img_name = img_path.name
        img_dest = os.path.join(ruta_salida_images, img_name)
        shutil.copy2(img_path, img_dest)
        
        # Agregar imagen a COCO
        coco_data["images"].append({
            "id": image_id,
            "file_name": img_name,
            "width": img_width,
            "height": img_height
        })
        
        # Procesar anotaciones YOLO
        label_path = Path(ruta_labels) / (img_path.stem + ".txt")
        
        if label_path.exists():
            with open(label_path, 'r') as f:
                lines = f.readlines()
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                parts = line.split()
                if len(parts) < 5:
                    continue
                
                try:
                    class_id = int(parts[0])
                    yolo_bbox = [float(x) for x in parts[1:5]]
                    
                    # Validar class_id
                    if class_id < 0 or class_id > 4:
                        continue
                    
                    # Convertir bbox
                    coco_bbox = convertir_yolo_a_coco_bbox(yolo_bbox, img_width, img_height)
                    
                    # Validar que el bbox sea válido
                    if coco_bbox is None:
                        continue
                    
                    # Calcular área
                    area = coco_bbox[2] * coco_bbox[3]
                    
                    # Validar área mínima
                    if area <= 0:
                        continue
                    
                    # Agregar anotación
                    coco_data["annotations"].append({
                        "id": annotation_id,
                        "image_id": image_id,
                        "category_id": class_id + 1,  # COCO usa IDs empezando en 1
                        "bbox": coco_bbox,
                        "area": area,
                        "iscrowd": 0
                    })
                    
                    annotation_id += 1
                    
                except Exception as e:
                    # Silenciar errores menores
                    continue
        else:
            # Imagen sin anotaciones (puede ser normal en algunos datasets)
            pass
        
        image_id += 1
        
        if image_id % 100 == 0:
            print(f"Procesadas {image_id} imágenes...")
    
    # Guardar archivo COCO
    coco_file = os.path.join(ruta_salida, split, "annotations.json")
    with open(coco_file, 'w', encoding='utf-8') as f:
        json.dump(coco_data, f, indent=2, ensure_ascii=False)
    
    print(f"\n[OK] Dataset {split} convertido:")
    print(f"  - Imagenes: {len(coco_data['images'])}")
    print(f"  - Anotaciones: {len(coco_data['annotations'])}")
    print(f"  - Categorias: {len(coco_data['categories'])}")
    print(f"  - Archivo COCO: {coco_file}")
    
    return coco_data

def main():
    """Función principal"""
    print("="*60)
    print("CONVERSOR YOLO A COCO PARA IMAGEAI")
    print("="*60)
    
    # Rutas
    ruta_dataset = "archive (3)"
    ruta_salida = "training/datasets"
    
    # Verificar que existe el dataset
    if not os.path.exists(ruta_dataset):
        print(f"❌ Error: No se encuentra el dataset en {ruta_dataset}")
        return
    
    # Crear directorios de salida
    os.makedirs(ruta_salida, exist_ok=True)
    
    # Procesar train y test
    print("\nClases del dataset:")
    for class_id, class_name in CLASES_YOLO.items():
        print(f"  {class_id}: {class_name}")
    
    # Procesar train
    if os.path.exists(os.path.join(ruta_dataset, "train", "images")):
        procesar_dataset_yolo(ruta_dataset, ruta_salida, "train")
    else:
        print("⚠️ No se encuentra carpeta train/images")
    
    # Procesar test (usaremos como validation)
    if os.path.exists(os.path.join(ruta_dataset, "test", "images")):
        # Crear carpeta validation
        os.makedirs(os.path.join(ruta_salida, "validation"), exist_ok=True)
        procesar_dataset_yolo(ruta_dataset, ruta_salida, "test")
        
        # Renombrar test a validation
        test_dir = os.path.join(ruta_salida, "test")
        val_dir = os.path.join(ruta_salida, "validation")
        if os.path.exists(test_dir) and not os.path.exists(val_dir):
            os.rename(test_dir, val_dir)
            # Renombrar también el archivo de anotaciones
            test_ann = os.path.join(val_dir, "annotations.json")
            if os.path.exists(test_ann):
                pass  # Ya está en validation
    else:
        print("⚠️ No se encuentra carpeta test/images")
    
    print("\n" + "="*60)
    print("[OK] CONVERSION COMPLETADA")
    print("="*60)
    print(f"\nDataset COCO guardado en: {ruta_salida}")
    print("\nPróximo paso: Ejecutar entrenamiento con:")
    print("  python entrenar_modelo_xray.py")

if __name__ == "__main__":
    main()

