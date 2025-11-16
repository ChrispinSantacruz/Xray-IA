"""
Script para verificar el estado del dataset
"""

import json
import os

def verificar_dataset():
    print("="*60)
    print("VERIFICACION DEL DATASET")
    print("="*60)
    
    # Verificar train
    train_ann = "training/datasets/train/annotations.json"
    if os.path.exists(train_ann):
        with open(train_ann, 'r', encoding='utf-8') as f:
            train_data = json.load(f)
        print(f"\nTRAIN:")
        print(f"  Imagenes: {len(train_data['images'])}")
        print(f"  Anotaciones: {len(train_data['annotations'])}")
        print(f"  Categorias: {len(train_data['categories'])}")
        
        if len(train_data['annotations']) == 0:
            print("  ⚠️ PROBLEMA: No hay anotaciones en train!")
    else:
        print("\nTRAIN: No encontrado")
    
    # Verificar validation
    val_ann = "training/datasets/validation/annotations.json"
    if os.path.exists(val_ann):
        with open(val_ann, 'r', encoding='utf-8') as f:
            val_data = json.load(f)
        print(f"\nVALIDATION:")
        print(f"  Imagenes: {len(val_data['images'])}")
        print(f"  Anotaciones: {len(val_data['annotations'])}")
        print(f"  Categorias: {len(val_data['categories'])}")
        
        if len(val_data['annotations']) == 0:
            print("  ⚠️ PROBLEMA: No hay anotaciones en validation!")
    else:
        print("\nVALIDATION: No encontrado")
    
    # Verificar estructura original
    print(f"\nESTRUCTURA ORIGINAL (archive (3)):")
    train_labels = "archive (3)/train/labels"
    test_labels = "archive (3)/test/labels"
    
    if os.path.exists(train_labels):
        import glob
        count = len(glob.glob(os.path.join(train_labels, "*.txt")))
        print(f"  Train labels: {count} archivos")
    else:
        print(f"  Train labels: NO EXISTE")
    
    if os.path.exists(test_labels):
        import glob
        count = len(glob.glob(os.path.join(test_labels, "*.txt")))
        print(f"  Test labels: {count} archivos")
    else:
        print(f"  Test labels: NO EXISTE")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    verificar_dataset()




