"""
Aplicación simplificada - Detección automática de objetos peligrosos
Muestra solo objetos peligrosos con cuadros delimitadores
"""

import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import os
import threading
from detector import DetectorObjetosPeligrosos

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
                self.barra_estado.config(text="Inicializando detector...", fg='#FFA500')
                self.detector = DetectorObjetosPeligrosos()
                self.barra_estado.config(text="Detector listo - Seleccione una imagen", fg='#4CAF50')
            except Exception as e:
                self.barra_estado.config(text=f"Error al inicializar detector: {str(e)}", fg='#FF0000')
        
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
                # Cargar imagen original
                self.imagen_actual = Image.open(ruta)
                
                # Ruta para imagen procesada
                ruta_salida = "temp_deteccion_peligrosos.jpg"
                
                # Detectar objetos (solo peligrosos)
                resultados = self.detector.detectar_objetos(
                    ruta,
                    ruta_salida,
                    mostrar_todo=False  # Solo objetos peligrosos
                )
                
                # Cargar imagen procesada
                self.imagen_procesada = Image.open(ruta_salida)
                
                # Mostrar en interfaz
                self.root.after(0, self._mostrar_resultados, resultados)
                
            except Exception as e:
                self.root.after(0, lambda: self.barra_estado.config(
                    text=f"Error: {str(e)}", 
                    fg='#FF0000'
                ))
        
        thread = threading.Thread(target=procesar, daemon=True)
        thread.start()
    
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
    root = tk.Tk()
    app = AppDeteccionSimple(root)
    root.mainloop()

if __name__ == "__main__":
    main()




