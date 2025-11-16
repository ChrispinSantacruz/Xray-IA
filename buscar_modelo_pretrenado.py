"""
Script para buscar y descargar modelos preentrenados específicos para rayos X
Alternativa al entrenamiento completo
"""

import os
import urllib.request
import urllib.error
import json

def log(mensaje):
    print(f"[INFO] {mensaje}")

def buscar_modelos_pretrenados():
    """
    Busca modelos preentrenados disponibles para detección en rayos X
    """
    log("="*60)
    log("BUSCANDO MODELOS PRETRENADOS PARA RAYOS X")
    log("="*60)
    
    # URLs conocidas de modelos preentrenados
    modelos_disponibles = [
        {
            "nombre": "YOLOv3 Preentrenado (General)",
            "url": "https://github.com/OlafenwaMoses/ImageAI/releases/download/1.0/yolov3.pt",
            "descripcion": "Modelo general YOLOv3 - No específico para rayos X",
            "tamaño": "~250 MB"
        },
        {
            "nombre": "TinyYOLOv3 Preentrenado",
            "url": "https://github.com/OlafenwaMoses/ImageAI/releases/download/1.0/tiny-yolov3.pt",
            "descripcion": "Versión ligera de YOLOv3 - Más rápido, menos preciso",
            "tamaño": "~33 MB"
        }
    ]
    
    log("\nModelos disponibles:")
    for i, modelo in enumerate(modelos_disponibles, 1):
        log(f"\n{i}. {modelo['nombre']}")
        log(f"   Descripción: {modelo['descripcion']}")
        log(f"   Tamaño: {modelo['tamaño']}")
        log(f"   URL: {modelo['url']}")
    
    log("\n" + "="*60)
    log("RECOMENDACION PARA TU HARDWARE (Ryzen 5 3500U + 8GB RAM):")
    log("="*60)
    log("\n1. USAR TinyYOLOv3 (más ligero)")
    log("   - Menor uso de memoria")
    log("   - Más rápido")
    log("   - Precisión aceptable")
    
    log("\n2. FINE-TUNING LIGERO (recomendado)")
    log("   - Usar TinyYOLOv3 como base")
    log("   - Entrenar solo últimas capas")
    log("   - Batch size: 2")
    log("   - Epocas: 10-20")
    log("   - Tiempo: 1-2 horas")
    
    log("\n3. USAR MODELO PRETRENADO SIN ENTRENAR")
    log("   - Funciona pero puede no detectar bien armas en rayos X")
    log("   - Es lo que estás usando actualmente")
    
    log("\n" + "="*60)
    log("OPCION RECOMENDADA:")
    log("="*60)
    log("\nEjecutar fine-tuning ligero:")
    log("  python entrenar_modelo_ligero.py")
    log("\nEsto usará TinyYOLOv3 y entrenará solo 10 épocas")
    log("Tiempo estimado: 1-2 horas en tu hardware")

def descargar_tiny_yolov3():
    """Descarga TinyYOLOv3 si no existe"""
    modelo_path = "models/tiny-yolov3.pt"
    
    if os.path.exists(modelo_path):
        log(f"TinyYOLOv3 ya existe: {modelo_path}")
        return modelo_path
    
    url = "https://github.com/OlafenwaMoses/ImageAI/releases/download/1.0/tiny-yolov3.pt"
    
    log(f"Descargando TinyYOLOv3 desde: {url}")
    log("Esto puede tardar varios minutos...")
    
    try:
        os.makedirs("models", exist_ok=True)
        urllib.request.urlretrieve(url, modelo_path)
        
        if os.path.exists(modelo_path):
            tamaño = os.path.getsize(modelo_path) / (1024 * 1024)
            log(f"TinyYOLOv3 descargado: {modelo_path} ({tamaño:.2f} MB)")
            return modelo_path
    except Exception as e:
        log(f"Error al descargar: {e}")
        return None

if __name__ == "__main__":
    buscar_modelos_pretrenados()
    log("\n¿Descargar TinyYOLOv3? (s/n): ", end="")
    respuesta = input().lower()
    if respuesta == 's':
        descargar_tiny_yolov3()




