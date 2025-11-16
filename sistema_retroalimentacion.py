"""
Sistema de retroalimentación para mejorar la detección
Aprende de las anotaciones manuales del usuario
"""

import os
import json
import glob
from datetime import datetime

def log(mensaje, nivel="INFO"):
    """Función de logging"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", flush=True)

def cargar_anotaciones_manuales():
    """
    Carga todas las anotaciones manuales guardadas
    
    Returns:
        Lista de anotaciones manuales
    """
    anotaciones = []
    
    if not os.path.exists("anotaciones_manuales"):
        return anotaciones
    
    archivos = glob.glob("anotaciones_manuales/*_manual.json")
    
    for archivo in archivos:
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                datos = json.load(f)
                anotaciones.extend(datos.get('anotaciones', []))
        except Exception as e:
            log(f"Error al cargar {archivo}: {e}", "ERROR")
    
    log(f"Cargadas {len(anotaciones)} anotaciones manuales de {len(archivos)} archivos")
    return anotaciones

def analizar_patrones_anotaciones():
    """
    Analiza las anotaciones manuales para encontrar patrones
    y mejorar la detección automática
    """
    anotaciones = cargar_anotaciones_manuales()
    
    if not anotaciones:
        log("No hay anotaciones manuales para analizar")
        return None
    
    # Analizar categorías
    categorias = {}
    tamanos = []
    
    for anotacion in anotaciones:
        categoria = anotacion.get('categoria', 'desconocido')
        categorias[categoria] = categorias.get(categoria, 0) + 1
        
        coords = anotacion.get('coordenadas', [])
        if len(coords) == 4:
            ancho = coords[2] - coords[0]
            alto = coords[3] - coords[1]
            area = ancho * alto
            relacion = max(ancho, alto) / min(ancho, alto) if min(ancho, alto) > 0 else 1
            tamanos.append({
                'ancho': ancho,
                'alto': alto,
                'area': area,
                'relacion': relacion,
                'categoria': categoria
            })
    
    log("Análisis de anotaciones manuales:")
    log(f"  - Total anotaciones: {len(anotaciones)}")
    log(f"  - Categorías: {categorias}")
    
    if tamanos:
        # Calcular promedios
        areas_armas = [t['area'] for t in tamanos if t['categoria'] == 'arma']
        areas_armas_blancas = [t['area'] for t in tamanos if t['categoria'] == 'arma blanca']
        relaciones_armas_blancas = [t['relacion'] for t in tamanos if t['categoria'] == 'arma blanca']
        
        if areas_armas:
            log(f"  - Área promedio armas: {sum(areas_armas) / len(areas_armas):.0f}")
        if areas_armas_blancas:
            log(f"  - Área promedio armas blancas: {sum(areas_armas_blancas) / len(areas_armas_blancas):.0f}")
        if relaciones_armas_blancas:
            log(f"  - Relación aspecto promedio armas blancas: {sum(relaciones_armas_blancas) / len(relaciones_armas_blancas):.2f}")
    
    return {
        'categorias': categorias,
        'tamanos': tamanos,
        'total': len(anotaciones)
    }

def obtener_parametros_mejorados():
    """
    Obtiene parámetros mejorados basados en anotaciones manuales
    
    Returns:
        dict: Parámetros ajustados para el detector
    """
    analisis = analizar_patrones_anotaciones()
    
    if not analisis:
        # Parámetros por defecto
        return {
            'conf_threshold': 0.05,
            'iou_threshold': 0.25,
            'max_detections': 300,
            'min_probabilidad_peligroso': 5,
            'relacion_aspecto_minima': 1.5
        }
    
    log("Aplicando mejoras aprendidas de anotaciones manuales...")
    
    tamanos = analisis.get('tamanos', [])
    categorias = analisis.get('categorias', {})
    
    # Parámetros base
    parametros = {
        'conf_threshold': 0.05,
        'iou_threshold': 0.25,
        'max_detections': 300,
        'min_probabilidad_peligroso': 5,
        'relacion_aspecto_minima': 1.5
    }
    
    # Ajustar basado en patrones
    if tamanos:
        # Analizar áreas de objetos marcados manualmente
        areas_armas = [t['area'] for t in tamanos if t['categoria'] == 'arma']
        areas_armas_blancas = [t['area'] for t in tamanos if t['categoria'] == 'arma blanca']
        
        # Si hay muchos objetos pequeños marcados manualmente, reducir umbral
        if areas_armas:
            area_promedio_armas = sum(areas_armas) / len(areas_armas)
            if area_promedio_armas < 3000:  # Objetos pequeños
                parametros['conf_threshold'] = 0.03  # Aún más sensible
                parametros['min_probabilidad_peligroso'] = 3
                log(f"  - Ajustado: objetos pequeños detectados (área promedio: {area_promedio_armas:.0f})")
        
        if areas_armas_blancas:
            area_promedio_armas_blancas = sum(areas_armas_blancas) / len(areas_armas_blancas)
            relaciones_armas_blancas = [t['relacion'] for t in tamanos if t['categoria'] == 'arma blanca']
            
            if relaciones_armas_blancas:
                relacion_promedio = sum(relaciones_armas_blancas) / len(relaciones_armas_blancas)
                parametros['relacion_aspecto_minima'] = max(1.3, relacion_promedio * 0.8)  # Ajustar basado en promedio
                log(f"  - Ajustado: relación aspecto armas blancas: {relacion_promedio:.2f}")
            
            if area_promedio_armas_blancas < 2000:  # Muy pequeños
                parametros['conf_threshold'] = min(parametros['conf_threshold'], 0.03)
                parametros['min_probabilidad_peligroso'] = 3
                log(f"  - Ajustado: armas blancas muy pequeñas detectadas")
    
    # Si hay muchas anotaciones manuales, el sistema necesita ser más sensible
    total_anotaciones = analisis.get('total', 0)
    if total_anotaciones > 10:
        parametros['conf_threshold'] = max(0.03, parametros['conf_threshold'] - 0.01)
        parametros['iou_threshold'] = max(0.2, parametros['iou_threshold'] - 0.05)
        log(f"  - Ajustado: muchas anotaciones manuales ({total_anotaciones}) - aumentando sensibilidad")
    
    log(f"Parámetros mejorados: conf={parametros['conf_threshold']}, iou={parametros['iou_threshold']}")
    
    return parametros

def guardar_estadisticas_aprendizaje():
    """
    Guarda estadísticas de aprendizaje para uso futuro
    """
    analisis = analizar_patrones_anotaciones()
    
    if not analisis:
        return
    
    parametros = obtener_parametros_mejorados()
    
    datos_aprendizaje = {
        'fecha_actualizacion': datetime.now().isoformat(),
        'total_anotaciones': analisis.get('total', 0),
        'categorias': analisis.get('categorias', {}),
        'parametros_optimizados': parametros,
        'estadisticas': {
            'areas_promedio': {},
            'relaciones_promedio': {}
        }
    }
    
    # Calcular estadísticas detalladas
    tamanos = analisis.get('tamanos', [])
    if tamanos:
        for categoria in ['arma', 'arma blanca', 'líquido']:
            objetos_cat = [t for t in tamanos if t['categoria'] == categoria]
            if objetos_cat:
                areas = [t['area'] for t in objetos_cat]
                relaciones = [t['relacion'] for t in objetos_cat]
                datos_aprendizaje['estadisticas']['areas_promedio'][categoria] = sum(areas) / len(areas)
                datos_aprendizaje['estadisticas']['relaciones_promedio'][categoria] = sum(relaciones) / len(relaciones) if relaciones else 0
    
    ruta_estadisticas = "anotaciones_manuales/estadisticas_aprendizaje.json"
    with open(ruta_estadisticas, 'w', encoding='utf-8') as f:
        json.dump(datos_aprendizaje, f, indent=2, ensure_ascii=False)
    
    log(f"Estadísticas de aprendizaje guardadas: {ruta_estadisticas}")
    return datos_aprendizaje

def cargar_parametros_aprendidos():
    """
    Carga parámetros aprendidos de estadísticas guardadas
    
    Returns:
        dict: Parámetros aprendidos o None si no existen
    """
    ruta_estadisticas = "anotaciones_manuales/estadisticas_aprendizaje.json"
    
    if os.path.exists(ruta_estadisticas):
        try:
            with open(ruta_estadisticas, 'r', encoding='utf-8') as f:
                datos = json.load(f)
                return datos.get('parametros_optimizados')
        except Exception as e:
            log(f"Error al cargar parámetros aprendidos: {e}", "ERROR")
    
    return None

def exportar_anotaciones_para_entrenamiento():
    """
    Exporta anotaciones manuales en formato para entrenamiento futuro
    """
    anotaciones = cargar_anotaciones_manuales()
    
    if not anotaciones:
        log("No hay anotaciones para exportar")
        return None
    
    # Crear estructura para entrenamiento
    datos_entrenamiento = {
        'version': '1.0',
        'fecha_exportacion': datetime.now().isoformat(),
        'total_anotaciones': len(anotaciones),
        'anotaciones': anotaciones
    }
    
    ruta_export = "anotaciones_manuales/export_entrenamiento.json"
    with open(ruta_export, 'w', encoding='utf-8') as f:
        json.dump(datos_entrenamiento, f, indent=2, ensure_ascii=False)
    
    log(f"Anotaciones exportadas para entrenamiento: {ruta_export}")
    return ruta_export

def actualizar_aprendizaje():
    """
    Actualiza el aprendizaje del sistema basado en anotaciones manuales
    Se llama automáticamente después de guardar anotaciones
    """
    log("Actualizando aprendizaje del sistema...")
    
    # Guardar estadísticas
    estadisticas = guardar_estadisticas_aprendizaje()
    
    if estadisticas:
        log("✓ Aprendizaje actualizado")
        log(f"  - Total anotaciones: {estadisticas['total_anotaciones']}")
        log(f"  - Parámetros optimizados guardados")
        return True
    
    return False

if __name__ == "__main__":
    log("="*60)
    log("SISTEMA DE RETROALIMENTACION")
    log("="*60)
    
    analisis = analizar_patrones_anotaciones()
    
    if analisis:
        # Actualizar aprendizaje
        actualizar_aprendizaje()
        
        log("\n¿Exportar anotaciones para entrenamiento? (s/n): ", end="")
        respuesta = input().lower()
        if respuesta == 's':
            exportar_anotaciones_para_entrenamiento()

