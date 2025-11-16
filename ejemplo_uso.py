"""
Ejemplo de uso del sistema de detección de objetos peligrosos
"""

from detector import DetectorObjetosPeligrosos
from asistente import AsistenteNormativa
import os

def ejemplo_deteccion():
    """Ejemplo básico de detección de objetos"""
    
    print("=" * 60)
    print("Sistema de Detección de Objetos Peligrosos - Ejemplo de Uso")
    print("=" * 60)
    
    # Verificar que existe una imagen de prueba
    imagen_prueba = "test_images/xray_luggage.jpg"
    
    if not os.path.exists(imagen_prueba):
        print(f"\n⚠️ No se encontró la imagen de prueba: {imagen_prueba}")
        print("Por favor, coloque una imagen de rayos X en la carpeta 'test_images'")
        print("O use la interfaz gráfica ejecutando: python main.py")
        return
    
    # Inicializar detector
    print("\n1. Inicializando detector...")
    try:
        detector = DetectorObjetosPeligrosos()
        print("✓ Detector inicializado correctamente")
    except Exception as e:
        print(f"✗ Error al inicializar detector: {e}")
        return
    
    # Detectar objetos
    print("\n2. Detectando objetos en la imagen...")
    try:
        resultados = detector.detectar_objetos(
            imagen_prueba,
            "resultado_deteccion.jpg",
            mostrar_todo=False
        )
        print("✓ Detección completada")
    except Exception as e:
        print(f"✗ Error durante la detección: {e}")
        return
    
    # Mostrar resultados
    print("\n3. Resultados de la detección:")
    print("-" * 60)
    print(f"Total de objetos detectados: {resultados['total_detectados']}")
    print(f"Objetos peligrosos: {resultados['total_peligrosos']}")
    
    if resultados['objetos_peligrosos']:
        print("\n⚠️ OBJETOS PELIGROSOS ENCONTRADOS:")
        for i, obj in enumerate(resultados['objetos_peligrosos'], 1):
            print(f"\n{i}. {obj['nombre'].upper()}")
            print(f"   Probabilidad: {obj['probabilidad']:.2f}%")
            print(f"   Categoría: {obj['categoria']}")
            print(f"   Coordenadas: {obj['coordenadas']}")
    else:
        print("\n✓ No se encontraron objetos peligrosos")
    
    # Consultar asistente
    print("\n4. Consultando asistente de normativa...")
    asistente = AsistenteNormativa()
    
    if resultados['objetos_peligrosos']:
        for obj in resultados['objetos_peligrosos']:
            info = asistente.obtener_info_objeto(obj['nombre'])
            print(f"\nNormativa para {obj['nombre']}:")
            print(f"  Categoría: {info['categoria']}")
            print(f"  Acción: {info['accion']}")
    
    print("\n" + "=" * 60)
    print("Ejemplo completado. Imagen guardada en: resultado_deteccion.jpg")
    print("=" * 60)

def ejemplo_asistente():
    """Ejemplo de uso del asistente"""
    
    print("\n" + "=" * 60)
    print("Ejemplo de Consultas al Asistente")
    print("=" * 60)
    
    asistente = AsistenteNormativa()
    
    consultas = [
        "¿Qué dice la normativa sobre armas?",
        "¿Puedo llevar líquidos en el equipaje?",
        "¿Los cuchillos están permitidos?",
        "Información sobre baterías de litio"
    ]
    
    for consulta in consultas:
        print(f"\nConsulta: {consulta}")
        print("-" * 60)
        respuesta = asistente.consultar(consulta)
        print(respuesta)

if __name__ == "__main__":
    # Ejecutar ejemplo de detección
    ejemplo_deteccion()
    
    # Ejecutar ejemplo de asistente
    ejemplo_asistente()




