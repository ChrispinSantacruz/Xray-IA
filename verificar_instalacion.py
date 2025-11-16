"""
Script para verificar que todas las dependencias están instaladas correctamente
"""

import sys

def verificar_modulo(modulo, nombre_display=None):
    """Verifica si un módulo está instalado"""
    if nombre_display is None:
        nombre_display = modulo
    
    try:
        __import__(modulo)
        print(f"[OK] {nombre_display} esta instalado")
        return True
    except ImportError:
        print(f"[FALTA] {nombre_display} NO esta instalado")
        return False

def main():
    print("=" * 60)
    print("Verificación de Instalación del Sistema")
    print("=" * 60)
    print()
    
    modulos_requeridos = [
        ('imageai', 'ImageAI'),
        ('torch', 'PyTorch'),
        ('torchvision', 'TorchVision'),
        ('cv2', 'OpenCV'),
        ('PIL', 'Pillow'),
        ('numpy', 'NumPy'),
        ('matplotlib', 'Matplotlib'),
        ('tkinter', 'Tkinter'),
    ]
    
    print("Verificando módulos requeridos...")
    print()
    
    todos_instalados = True
    for modulo, nombre in modulos_requeridos:
        if not verificar_modulo(modulo, nombre):
            todos_instalados = False
    
    print()
    print("=" * 60)
    
    if todos_instalados:
        print("[OK] TODAS las dependencias estan instaladas correctamente")
        print()
        print("El sistema esta listo para usar.")
        print("Ejecuta: python main.py")
    else:
        print("[FALTA] Faltan algunas dependencias")
        print()
        print("Por favor, instala las dependencias faltantes ejecutando:")
        print("  pip install -r requirements.txt")
    
    print("=" * 60)
    
    # Verificar si existe el modelo
    import os
    modelo_path = "models/yolov3.pt"
    if os.path.exists(modelo_path):
        print()
        print(f"[OK] Modelo encontrado en: {modelo_path}")
    else:
        print()
        print("[INFO] El modelo se descargara automaticamente en la primera ejecucion")
    
    return todos_instalados

if __name__ == "__main__":
    exit(0 if main() else 1)

