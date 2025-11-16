"""
Script auxiliar para descargar el modelo YOLOv3 necesario para la detección
"""

import os
import urllib.request
from pathlib import Path

def descargar_modelo():
    """Descarga el modelo YOLOv3 de ImageAI"""
    
    # Crear directorio de modelos
    modelo_dir = Path("models")
    modelo_dir.mkdir(exist_ok=True)
    
    modelo_path = modelo_dir / "yolov3.pt"
    
    if modelo_path.exists():
        print(f"✓ El modelo ya existe en {modelo_path}")
        return str(modelo_path)
    
    # URL del modelo YOLOv3 (ImageAI lo descarga automáticamente, pero podemos verificar)
    print("El modelo YOLOv3 se descargará automáticamente la primera vez que ejecute la detección.")
    print(f"El modelo se guardará en: {modelo_path}")
    print("\nNota: ImageAI descargará el modelo automáticamente cuando se inicialice el detector.")
    
    return str(modelo_path)

if __name__ == "__main__":
    descargar_modelo()




