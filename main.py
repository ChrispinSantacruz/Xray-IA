"""
Aplicación simplificada - Detección automática de objetos peligrosos
Muestra solo objetos peligrosos con cuadros delimitadores
"""

import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import os
import threading
import sys
from datetime import datetime
from detector import DetectorObjetosPeligrosos

def log(mensaje, nivel="INFO"):
    """Función de logging con timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", file=sys.stdout, flush=True)

class AppDeteccionSimple:
    """
    Aplicación simplificada para detección de objetos peligrosos
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Detección de Objetos Peligrosos - Rayos X")
        self.root.geometry("1000x700")
        self.root.configure(bg='#1e1e1e')
        
        # Inicializar componentes
        self.detector = None
        self.imagen_actual = None
        self.ruta_imagen_actual = None
        
        # Crear interfaz
        self._crear_interfaz()
        
        # Inicializar detector en segundo plano
        self._inicializar_detector()
    
    def _crear_interfaz(self):
        """Crea la interfaz simplificada"""
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = tk.Label(
            main_frame,
            text="🔍 Detección de Objetos Peligrosos",
            font=("Arial", 18, "bold"),
            bg='#1e1e1e',
            fg='white'
        )
        titulo.pack(pady=(0, 20))
        
        # Panel de control
        panel_control = ttk.Frame(main_frame)
        panel_control.pack(fill=tk.X, pady=(0, 10))
        
        # Botón para seleccionar imagen
        btn_seleccionar = tk.Button(
            panel_control,
            text="📁 Seleccionar Imagen de Rayos X",
            command=self._seleccionar_imagen,
            font=("Arial", 12),
            bg='#4CAF50',
            fg='white',
            padx=20,
            pady=10,
            relief=tk.FLAT,
            cursor="hand2"
        )
        btn_seleccionar.pack(side=tk.LEFT, padx=5)
        
        # Botón para marcar objetos manualmente (retroalimentación)
        btn_marcar = tk.Button(
            panel_control,
            text="✏️ Marcar Objetos Manualmente",
            command=self._marcar_manual,
            font=("Arial", 11),
            bg='#2196F3',
            fg='white',
            padx=15,
            pady=10,
            relief=tk.FLAT,
            cursor="hand2"
        )
        btn_marcar.pack(side=tk.LEFT, padx=5)
        
        # Área de visualización
        frame_imagen = ttk.Frame(main_frame)
        frame_imagen.pack(fill=tk.BOTH, expand=True)
        
        # Canvas para mostrar imagen
        self.canvas = tk.Canvas(
            frame_imagen,
            bg='#2b2b2b',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Panel de resultados (solo objetos peligrosos)
        self.panel_resultados = tk.Frame(
            main_frame,
            bg='#2b2b2b',
            relief=tk.SUNKEN,
            bd=2
        )
        self.panel_resultados.pack(fill=tk.X, pady=(10, 0))
        
        # Etiqueta de resultados
        self.label_resultados = tk.Label(
            self.panel_resultados,
            text="Seleccione una imagen para comenzar",
            font=("Arial", 11),
            bg='#2b2b2b',
            fg='white',
            anchor=tk.W,
            justify=tk.LEFT,
            padx=10,
            pady=10
        )
        self.label_resultados.pack(fill=tk.X)
        
        # Barra de estado
        self.barra_estado = tk.Label(
            main_frame,
            text="Listo - Seleccione una imagen",
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg='#1e1e1e',
            fg='#4CAF50',
            font=("Arial", 9)
        )
        self.barra_estado.pack(fill=tk.X, pady=(10, 0))
        
        # Mensaje inicial en el canvas
        self._mostrar_mensaje_inicial()
    
    def _mostrar_mensaje_inicial(self):
        """Muestra un mensaje inicial en el canvas"""
        self.canvas.delete("all")
        texto = "📁 Seleccione una imagen de rayos X\npara detectar objetos peligrosos"
        self.canvas.create_text(
            self.canvas.winfo_width() // 2 if self.canvas.winfo_width() > 1 else 400,
            self.canvas.winfo_height() // 2 if self.canvas.winfo_height() > 1 else 300,
            text=texto,
            font=("Arial", 16),
            fill="white",
            justify=tk.CENTER
        )
    
    def _inicializar_detector(self):
        """Inicializa el detector en un hilo separado"""
        def inicializar():
            try:
                log("Iniciando carga del detector...")
                self.barra_estado.config(text="Inicializando detector...", fg='#FFA500')
                
                # Intentar usar YOLOv8 de Hugging Face primero (mejor para armas)
                try:
                    log("Intentando usar YOLOv8 de Hugging Face (especifico para armas)...")
                    from detector_yolov8 import DetectorYOLOv8
                    self.detector = DetectorYOLOv8()
                    modelo_usado = "YOLOv8 (Hugging Face)"
                    log("✓ Detector YOLOv8 inicializado (especifico para armas)")
                except Exception as e:
                    log(f"YOLOv8 no disponible: {e}", "INFO")
                    log("Usando detector YOLOv3 preentrenado...")
                    from detector import DetectorObjetosPeligrosos
                    self.detector = DetectorObjetosPeligrosos()
                    modelo_usado = "YOLOv3 (Preentrenado)"
                    log("✓ Detector YOLOv3 inicializado")
                
                log(f"Modelo activo: {modelo_usado}")
                self.root.after(0, lambda: self.barra_estado.config(
                    text=f"Detector listo ({modelo_usado}) - Seleccione una imagen", 
                    fg='#4CAF50'
                ))
            except Exception as e:
                error_msg = f"Error al inicializar detector: {str(e)}"
                log(f"ERROR: {error_msg}", "ERROR")
                import traceback
                log(f"Traceback completo:\n{traceback.format_exc()}", "ERROR")
                self.root.after(0, lambda: self.barra_estado.config(
                    text=error_msg, 
                    fg='#FF0000'
                ))
        
        thread = threading.Thread(target=inicializar, daemon=True)
        thread.start()
    
    def _seleccionar_imagen(self):
        """Selecciona y procesa automáticamente una imagen"""
        ruta = filedialog.askopenfilename(
            title="Seleccionar imagen de rayos X",
            filetypes=[
                ("Imágenes", "*.jpg *.jpeg *.png *.bmp"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if ruta and self.detector:
            self.ruta_imagen_actual = ruta
            self.barra_estado.config(text="Procesando imagen...", fg='#FFA500')
            # Procesar automáticamente
            self._procesar_imagen(ruta)
        elif not self.detector:
            self.barra_estado.config(text="Espere, el detector se está inicializando...", fg='#FFA500')
    
    def _procesar_imagen(self, ruta):
        """Procesa la imagen automáticamente y muestra solo objetos peligrosos"""
        def procesar():
            try:
                log(f"Procesando imagen: {ruta}")
                self.root.after(0, lambda: self.barra_estado.config(
                    text="Cargando imagen...", 
                    fg='#FFA500'
                ))
                
                # Guardar ruta para el marcador manual
                self.ruta_imagen_actual = ruta
                
                # Cargar imagen original
                log("Abriendo imagen...")
                self.imagen_actual = Image.open(ruta)
                log(f"Tamaño de imagen: {self.imagen_actual.size}")
                
                # Verificar que el detector esté listo
                if self.detector is None:
                    log("ERROR: El detector aún no está inicializado", "ERROR")
                    self.root.after(0, lambda: self.barra_estado.config(
                        text="Error: Detector no inicializado. Espere un momento...", 
                        fg='#FF0000'
                    ))
                    return
                
                # Ruta para imagen procesada
                ruta_salida = "temp_deteccion_peligrosos.jpg"
                
                self.root.after(0, lambda: self.barra_estado.config(
                    text="Ejecutando detección de objetos... (esto puede tardar)", 
                    fg='#FFA500'
                ))
                
                # Detectar objetos (mostrar todos para debugging)
                log("Iniciando detección de objetos peligrosos...")
                log("NOTA: Mostrando TODOS los objetos detectados para verificar detección")
                resultados = self.detector.detectar_objetos(
                    ruta,
                    ruta_salida,
                    mostrar_todo=True,  # Mostrar todos para ver qué detecta
                    preprocesar=False  # Deshabilitar preprocesamiento que puede interferir
                )
                
                log("Detección completada, cargando imagen procesada...")
                self.root.after(0, lambda: self.barra_estado.config(
                    text="Cargando resultados...", 
                    fg='#FFA500'
                ))
                
                # Cargar imagen procesada
                self.imagen_procesada = Image.open(ruta_salida)
                log("Imagen procesada cargada")
                
                # Guardar resultados para el marcador manual
                self.resultados_actuales = resultados
                
                # Mostrar en interfaz
                log("Mostrando resultados en interfaz...")
                self.root.after(0, self._mostrar_resultados, resultados)
                log("✓ Proceso completado exitosamente")
                
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                log(f"ERROR durante procesamiento: {error_msg}", "ERROR")
                import traceback
                log(f"Traceback completo:\n{traceback.format_exc()}", "ERROR")
                self.root.after(0, lambda: self.barra_estado.config(
                    text=error_msg, 
                    fg='#FF0000'
                ))
        
        thread = threading.Thread(target=procesar, daemon=True)
        thread.start()
    
    def _marcar_manual(self):
        """Abre el marcador manual para retroalimentación"""
        if not hasattr(self, 'imagen_actual') or self.imagen_actual is None:
            from tkinter import messagebox
            messagebox.showwarning("Advertencia", "Primero selecciona y procesa una imagen.")
            return
        
        # Obtener ruta de la imagen original
        if not hasattr(self, 'ruta_imagen_actual') or not self.ruta_imagen_actual:
            from tkinter import messagebox
            messagebox.showwarning("Advertencia", "No hay imagen procesada.")
            return
        
        log("Abriendo marcador manual para retroalimentación...")
        
        def aplicar_anotaciones(anotaciones):
            """Callback cuando se guardan anotaciones manuales"""
            log(f"Aplicando {len(anotaciones)} anotaciones manuales...")
            
            # Combinar con detecciones existentes
            if hasattr(self, 'resultados_actuales'):
                # Agregar anotaciones manuales a los resultados
                objetos_peligrosos = self.resultados_actuales.get('objetos_peligrosos', [])
                objetos_peligrosos.extend(anotaciones)
                self.resultados_actuales['objetos_peligrosos'] = objetos_peligrosos
                self.resultados_actuales['total_peligrosos'] = len(objetos_peligrosos)
                
                # Redibujar imagen con anotaciones manuales
                self._redibujar_con_anotaciones_manuales(anotaciones)
                
                # Actualizar resultados en la interfaz
                self._mostrar_resultados(self.resultados_actuales)
                
                log(f"Anotaciones manuales aplicadas. Total objetos: {len(objetos_peligrosos)}")
        
        try:
            from marcador_manual import MarcadorManual
            marcador = MarcadorManual(self.ruta_imagen_actual, callback=aplicar_anotaciones)
        except Exception as e:
            log(f"Error al abrir marcador manual: {e}", "ERROR")
            from tkinter import messagebox
            messagebox.showerror("Error", f"No se pudo abrir el marcador manual:\n{e}")
    
    def _redibujar_con_anotaciones_manuales(self, anotaciones_manuales):
        """Redibuja la imagen incluyendo anotaciones manuales"""
        try:
            import cv2
            
            # Cargar imagen original
            imagen = cv2.imread(self.ruta_imagen_actual)
            if imagen is None:
                return
            
            # Cargar imagen procesada existente si existe
            if os.path.exists("temp_deteccion_peligrosos.jpg"):
                imagen = cv2.imread("temp_deteccion_peligrosos.jpg")
            
            # Dibujar anotaciones manuales
            for anotacion in anotaciones_manuales:
                coords = anotacion['coordenadas']
                categoria = anotacion['categoria']
                
                # Color según categoría
                if categoria == 'arma':
                    color = (0, 0, 255)  # Rojo BGR
                elif categoria == 'arma blanca':
                    color = (0, 165, 255)  # Naranja BGR
                elif categoria == 'líquido':
                    color = (0, 255, 255)  # Amarillo BGR
                else:
                    color = (255, 0, 0)  # Azul BGR
                
                # Dibujar rectángulo
                cv2.rectangle(imagen,
                            (coords[0], coords[1]),
                            (coords[2], coords[3]),
                            color, 4)
                
                # Texto
                texto = f"{categoria.upper()}: MANUAL"
                cv2.putText(imagen, texto,
                          (coords[0], coords[1] - 10),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                          color, 2)
            
            # Guardar imagen actualizada
            cv2.imwrite("temp_deteccion_peligrosos.jpg", imagen)
            self.imagen_procesada = Image.open("temp_deteccion_peligrosos.jpg")
            self._mostrar_imagen(self.imagen_procesada)
            
        except Exception as e:
            log(f"Error al redibujar con anotaciones manuales: {e}", "ERROR")
    
    def _mostrar_resultados(self, resultados):
        """Muestra los resultados en la interfaz"""
        # Mostrar imagen
        self._mostrar_imagen(self.imagen_procesada)
        
        # Actualizar resultados
        if resultados['total_peligrosos'] > 0:
            # Hay objetos peligrosos
            texto_resultados = f"⚠️ ALERTA: {resultados['total_peligrosos']} objeto(s) peligroso(s) detectado(s)\n\n"
            
            for i, obj in enumerate(resultados['objetos_peligrosos'], 1):
                texto_resultados += f"{i}. {obj['nombre'].upper()} "
                texto_resultados += f"({obj['probabilidad']:.1f}%)\n"
                if obj['categoria']:
                    texto_resultados += f"   Categoría: {obj['categoria'].upper()}\n"
                texto_resultados += "\n"
            
            self.label_resultados.config(
                text=texto_resultados,
                fg='#FF0000',
                font=("Arial", 11, "bold")
            )
            self.barra_estado.config(
                text=f"⚠️ {resultados['total_peligrosos']} objeto(s) peligroso(s) detectado(s)",
                fg='#FF0000'
            )
        else:
            # No hay objetos peligrosos
            self.label_resultados.config(
                text="✅ No se detectaron objetos peligrosos",
                fg='#4CAF50',
                font=("Arial", 11)
            )
            self.barra_estado.config(
                text="✅ Imagen procesada - No se detectaron objetos peligrosos",
                fg='#4CAF50'
            )
    
    def _mostrar_imagen(self, imagen):
        """Muestra una imagen en el canvas"""
        # Obtener tamaño del canvas
        self.canvas.update()
        ancho_canvas = self.canvas.winfo_width()
        alto_canvas = self.canvas.winfo_height()
        
        if ancho_canvas < 10 or alto_canvas < 10:
            ancho_canvas = 900
            alto_canvas = 500
        
        # Redimensionar imagen manteniendo aspecto
        ancho_img, alto_img = imagen.size
        ratio = min(
            (ancho_canvas - 20) / ancho_img,
            (alto_canvas - 20) / alto_img,
            1.0
        )
        
        nuevo_ancho = int(ancho_img * ratio)
        nuevo_alto = int(alto_img * ratio)
        
        imagen_redimensionada = imagen.resize(
            (nuevo_ancho, nuevo_alto),
            Image.Resampling.LANCZOS
        )
        
        self.imagen_tk = ImageTk.PhotoImage(imagen_redimensionada)
        
        # Limpiar y mostrar
        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0, 0, nuevo_ancho, nuevo_alto))
        
        # Centrar imagen
        x = (ancho_canvas - nuevo_ancho) // 2
        y = (alto_canvas - nuevo_alto) // 2
        self.canvas.create_image(x, y, anchor=tk.NW, image=self.imagen_tk)
        
        # Guardar posición para redibujar al redimensionar
        self.canvas.bind('<Configure>', self._redibujar_imagen)
    
    def _redibujar_imagen(self, event=None):
        """Redibuja la imagen cuando se redimensiona la ventana"""
        if hasattr(self, 'imagen_procesada') and self.imagen_procesada:
            self._mostrar_imagen(self.imagen_procesada)

def main():
    """Función principal"""
    log("=" * 60)
    log("INICIANDO APLICACION DE DETECCION DE OBJETOS PELIGROSOS")
    log("=" * 60)
    log("Versión: 1.0 - Modo Simplificado")
    log("=" * 60)
    
    try:
        root = tk.Tk()
        app = AppDeteccionSimple(root)
        log("Interfaz gráfica creada")
        log("Iniciando loop principal...")
        root.mainloop()
    except Exception as e:
        log(f"ERROR fatal: {str(e)}", "ERROR")
        import traceback
        log(f"Traceback:\n{traceback.format_exc()}", "ERROR")
        raise

if __name__ == "__main__":
    main()

