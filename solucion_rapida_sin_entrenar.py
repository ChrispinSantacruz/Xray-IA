"""
Solución rápida: Usar modelo preentrenado con mejoras
Sin necesidad de entrenar - Optimizado para hardware limitado
"""

import os
from detector import DetectorObjetosPeligrosos

def main():
    print("="*60)
    print("SOLUCION RAPIDA - SIN ENTRENAMIENTO")
    print("="*60)
    print("\nUsando modelo preentrenado YOLOv3 con mejoras:")
    print("  - Umbral reducido (15% en lugar de 30%)")
    print("  - Deteccion por forma de objetos")
    print("  - Logs detallados")
    print("\nVentajas:")
    print("  - No requiere entrenamiento")
    print("  - Funciona inmediatamente")
    print("  - Bajo uso de recursos")
    print("\nLimitaciones:")
    print("  - Puede no detectar bien armas en rayos X")
    print("  - Precisión limitada")
    print("\n" + "="*60)
    print("\nPara mejor precision, considera:")
    print("  1. Entrenar en Google Colab (gratis, con GPU)")
    print("  2. Usar fine-tuning ligero (1-2 horas)")
    print("  3. Ajustar parametros manualmente")
    print("\n" + "="*60)
    
    # Inicializar detector
    print("\nInicializando detector...")
    try:
        detector = DetectorObjetosPeligrosos()
        print("\n[OK] Detector listo")
        print("\nEl modelo preentrenado esta configurado con mejoras")
        print("Ejecuta: python main.py para usar la aplicacion")
    except Exception as e:
        print(f"\n[ERROR] {e}")

if __name__ == "__main__":
    main()




