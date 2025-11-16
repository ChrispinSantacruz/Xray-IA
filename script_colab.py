"""
Script Python para ejecutar en Google Colab
Copia y pega este código en celdas de Colab
"""

# ============================================================================
# CELDA 1: Instalar Dependencias
# ============================================================================
"""
!pip install imageai torch torchvision opencv-python pillow numpy matplotlib tqdm -q
print("Dependencias instaladas")
"""

# ============================================================================
# CELDA 2: Subir Dataset
# ============================================================================
"""
from google.colab import files
import zipfile
import os

print("Sube el archivo ZIP del dataset (archive (3).zip)")
uploaded = files.upload()

for filename in uploaded.keys():
    if filename.endswith('.zip'):
        print(f"Extrayendo {filename}...")
        with zipfile.ZipFile(filename, 'r') as zip_ref:
            zip_ref.extractall('.')
        print("✓ Dataset extraído")
        break
"""

# ============================================================================
# CELDA 3: Script de Conversión YOLO a COCO
# ============================================================================
"""
import os
import json
from pathlib import Path
from PIL import Image
import shutil

CLASES_YOLO = {0: "gun", 1: "knife", 2: "bottle", 3: "scissors", 4: "laptop"}

def convertir_yolo_a_coco_bbox(yolo_bbox, img_width, img_height):
    x_center, y_center, width, height = yolo_bbox
    if width <= 0 or height <= 0:
        return None
    x_center_abs = x_center * img_width
    y_center_abs = y_center * img_height
    width_abs = width * img_width
    height_abs = height * img_height
    x = x_center_abs - (width_abs / 2)
    y = y_center_abs - (height_abs / 2)
    x = max(0, x)
    y = max(0, y)
    width_abs = min(width_abs, img_width - x)
    height_abs = min(height_abs, img_height - y)
    if width_abs <= 0 or height_abs <= 0:
        return None
    return [x, y, width_abs, height_abs]

def procesar_dataset_yolo(ruta_dataset, ruta_salida, split="train"):
    ruta_imagenes = os.path.join(ruta_dataset, split, "images")
    ruta_labels = os.path.join(ruta_dataset, split, "labels")
    ruta_salida_images = os.path.join(ruta_salida, split, "images")
    os.makedirs(ruta_salida_images, exist_ok=True)
    
    coco_data = {
        "info": {"description": "X-ray Baggage Detection", "version": "1.0"},
        "licenses": [{"id": 1, "name": "CC BY 4.0"}],
        "images": [],
        "annotations": [],
        "categories": []
    }
    
    for class_id, class_name in CLASES_YOLO.items():
        coco_data["categories"].append({
            "id": class_id + 1,
            "name": class_name,
            "supercategory": "prohibited_item" if class_name in ["gun", "knife", "scissors", "bottle"] else "item"
        })
    
    imagen_files = list(Path(ruta_imagenes).glob("*.jpg"))
    print(f"Procesando {len(imagen_files)} imagenes de {split}...")
    
    annotation_id = 1
    image_id = 1
    
    for img_path in imagen_files:
        try:
            img = Image.open(img_path)
            img_width, img_height = img.size
        except:
            continue
        
        img_name = img_path.name
        img_dest = os.path.join(ruta_salida_images, img_name)
        shutil.copy2(img_path, img_dest)
        
        coco_data["images"].append({
            "id": image_id,
            "file_name": img_name,
            "width": img_width,
            "height": img_height
        })
        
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
                    if class_id < 0 or class_id > 4:
                        continue
                    yolo_bbox = [float(x) for x in parts[1:5]]
                    coco_bbox = convertir_yolo_a_coco_bbox(yolo_bbox, img_width, img_height)
                    if coco_bbox is None:
                        continue
                    area = coco_bbox[2] * coco_bbox[3]
                    if area <= 0:
                        continue
                    coco_data["annotations"].append({
                        "id": annotation_id,
                        "image_id": image_id,
                        "category_id": class_id + 1,
                        "bbox": coco_bbox,
                        "area": area,
                        "iscrowd": 0
                    })
                    annotation_id += 1
                except:
                    continue
        image_id += 1
        if image_id % 500 == 0:
            print(f"  Procesadas {image_id} imagenes...")
    
    coco_file = os.path.join(ruta_salida, split, "annotations.json")
    with open(coco_file, 'w', encoding='utf-8') as f:
        json.dump(coco_data, f, indent=2, ensure_ascii=False)
    
    print(f"[OK] {split}: {len(coco_data['images'])} imagenes, {len(coco_data['annotations'])} anotaciones")
    return coco_data

# Buscar dataset
dataset_paths = ['archive (3)', 'archive(3)', 'archive', 'dataset']
ruta_dataset = None
for path in dataset_paths:
    if os.path.exists(path) and os.path.exists(os.path.join(path, 'train', 'images')):
        ruta_dataset = path
        break

if ruta_dataset is None:
    print("ERROR: No se encuentra el dataset")
else:
    print(f"Dataset encontrado en: {ruta_dataset}")
    os.makedirs('training/datasets', exist_ok=True)
    procesar_dataset_yolo(ruta_dataset, 'training/datasets', 'train')
    os.makedirs('training/datasets/validation', exist_ok=True)
    procesar_dataset_yolo(ruta_dataset, 'training/datasets', 'test')
    if os.path.exists('training/datasets/test'):
        if os.path.exists('training/datasets/validation'):
            shutil.rmtree('training/datasets/validation')
        os.rename('training/datasets/test', 'training/datasets/validation')
    print("\n[OK] Conversion completada")
"""

# ============================================================================
# CELDA 4: Verificar GPU
# ============================================================================
"""
import torch
print(f"CUDA disponible: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"Memoria GPU: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
else:
    print("⚠️ No hay GPU. Ve a Runtime > Change runtime type > GPU")
"""

# ============================================================================
# CELDA 5: Entrenar Modelo
# ============================================================================
"""
from imageai.Detection.Custom import DetectionModelTrainer
from datetime import datetime

def log(mensaje):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {mensaje}")

log("="*60)
log("INICIANDO ENTRENAMIENTO EN COLAB")
log("="*60)

object_names = ["gun", "knife", "bottle", "scissors", "laptop"]

log("Inicializando entrenador...")
trainer = DetectionModelTrainer()
trainer.setModelTypeAsYOLOv3()
trainer.setDataDirectory(data_directory="training/datasets")

log("Configuracion:")
log("  - Modelo: YOLOv3")
log("  - Batch size: 16")
log("  - Epocas: 50")
log("  - Clases: gun, knife, bottle, scissors, laptop")

trainer.setTrainConfig(
    object_names_array=object_names,
    batch_size=16,
    num_experiments=50,
    train_from_pretrained_model=None
)

log("\n" + "="*60)
log("INICIANDO ENTRENAMIENTO")
log("="*60)
log("Tiempo estimado: 2-4 horas con GPU")
log("="*60 + "\n")

trainer.trainModel()

log("\n" + "="*60)
log("ENTRENAMIENTO COMPLETADO")
log("="*60)
"""

# ============================================================================
# CELDA 6: Descargar Modelo
# ============================================================================
"""
import zipfile
import glob
import os
from google.colab import files

modelos = glob.glob("training/models/*.h5")
if modelos:
    mejor_modelo = max(modelos, key=os.path.getmtime)
    modelo_json = mejor_modelo.replace('.h5', '.json')
    
    zip_filename = 'modelo_entrenado_xray.zip'
    with zipfile.ZipFile(zip_filename, 'w') as zipf:
        zipf.write(mejor_modelo, os.path.basename(mejor_modelo))
        if os.path.exists(modelo_json):
            zipf.write(modelo_json, os.path.basename(modelo_json))
    
    print(f"Modelo empaquetado: {zip_filename}")
    print(f"Tamaño: {os.path.getsize(zip_filename) / (1024*1024):.2f} MB")
    print("\nDescargando...")
    
    files.download(zip_filename)
    
    print("\n[OK] Modelo descargado")
    print("\nPara usar:")
    print("1. Extrae el ZIP en tu proyecto")
    print("2. Coloca en training/models/")
    print("3. Ejecuta: python main.py")
else:
    print("⚠️ No se encontraron modelos")
"""



