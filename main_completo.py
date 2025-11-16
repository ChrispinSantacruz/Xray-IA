"""
Aplicación principal - Sistema de Detección de Objetos Peligrosos en Equipaje por Rayos X
Interfaz gráfica para carga de imágenes, detección y consulta de normativa
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import os
import threading
from detector import DetectorObjetosPeligrosos
from asistente import AsistenteNormativa

class AppDeteccionObjetos:
    """
    Aplicación principal con interfaz gráfica
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Detección de Objetos Peligrosos - Rayos X")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2b2b2b')
        
        # Inicializar componentes
        self.detector = None
        self.asistente = AsistenteNormativa()
        self.imagen_actual = None
        self.imagen_procesada = None
        self.ruta_imagen_actual = None
        
        # Crear interfaz
        self._crear_interfaz()
        
        # Inicializar detector en segundo plano
        self._inicializar_detector()
    
    def _crear_interfaz(self):
        """Crea los componentes de la interfaz gráfica"""
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        titulo = tk.Label(
            main_frame,
            text="🔍 Sistema de Detección de Objetos Peligrosos en Equipaje",
            font=("Arial", 16, "bold"),
            bg='#2b2b2b',
            fg='white'
        )
        titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Panel izquierdo - Imágenes
        panel_imagen = ttk.LabelFrame(main_frame, text="Visualización de Imágenes", padding="10")
        panel_imagen.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        panel_imagen.columnconfigure(0, weight=1)
        panel_imagen.rowconfigure(1, weight=1)
        
        # Botones de control
        frame_botones = ttk.Frame(panel_imagen)
        frame_botones.grid(row=0, column=0, pady=(0, 10), sticky=(tk.W, tk.E))
        
        btn_cargar = ttk.Button(
            frame_botones,
            text="📁 Cargar Imagen",
            command=self._cargar_imagen
        )
        btn_cargar.pack(side=tk.LEFT, padx=5)
        
        btn_detectar = ttk.Button(
            frame_botones,
            text="🔍 Detectar Objetos",
            command=self._detectar_objetos,
            state=tk.DISABLED
        )
        btn_detectar.pack(side=tk.LEFT, padx=5)
        self.btn_detectar = btn_detectar
        
        # Área de visualización de imagen
        frame_imagen = ttk.Frame(panel_imagen)
        frame_imagen.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        frame_imagen.columnconfigure(0, weight=1)
        frame_imagen.rowconfigure(0, weight=1)
        
        # Canvas para mostrar imagen
        self.canvas = tk.Canvas(
            frame_imagen,
            bg='#1e1e1e',
            highlightthickness=0
        )
        self.canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbars para canvas
        v_scrollbar = ttk.Scrollbar(frame_imagen, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.canvas.configure(yscrollcommand=v_scrollbar.set)
        
        h_scrollbar = ttk.Scrollbar(frame_imagen, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.canvas.configure(xscrollcommand=h_scrollbar.set)
        
        # Panel derecho - Información y Asistente
        panel_derecho = ttk.Frame(main_frame)
        panel_derecho.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        panel_derecho.columnconfigure(0, weight=1)
        panel_derecho.rowconfigure(0, weight=1)
        panel_derecho.rowconfigure(1, weight=1)
        
        # Panel de resultados de detección
        panel_resultados = ttk.LabelFrame(panel_derecho, text="Resultados de Detección", padding="10")
        panel_resultados.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 5))
        panel_resultados.columnconfigure(0, weight=1)
        panel_resultados.rowconfigure(0, weight=1)
        
        # Área de texto para resultados
        self.texto_resultados = scrolledtext.ScrolledText(
            panel_resultados,
            height=15,
            wrap=tk.WORD,
            bg='#1e1e1e',
            fg='white',
            font=("Arial", 10)
        )
        self.texto_resultados.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Panel del asistente
        panel_asistente = ttk.LabelFrame(panel_derecho, text="🤖 Asistente de Normativa", padding="10")
        panel_asistente.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        panel_asistente.columnconfigure(0, weight=1)
        panel_asistente.rowconfigure(0, weight=1)
        
        # Área de consulta
        frame_consulta = ttk.Frame(panel_asistente)
        frame_consulta.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        frame_consulta.columnconfigure(0, weight=1)
        
        label_consulta = ttk.Label(frame_consulta, text="Consulta:")
        label_consulta.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.entry_consulta = ttk.Entry(frame_consulta, font=("Arial", 10))
        self.entry_consulta.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        self.entry_consulta.bind('<Return>', lambda e: self._consultar_asistente())
        
        btn_consultar = ttk.Button(
            frame_consulta,
            text="💬 Consultar",
            command=self._consultar_asistente
        )
        btn_consultar.grid(row=1, column=1, padx=(5, 0))
        
        # Área de respuesta del asistente
        self.texto_asistente = scrolledtext.ScrolledText(
            panel_asistente,
            height=10,
            wrap=tk.WORD,
            bg='#1e1e1e',
            fg='white',
            font=("Arial", 10)
        )
        self.texto_asistente.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(5, 0))
        
        # Mensaje inicial
        mensaje_inicial = "Bienvenido al Sistema de Detección de Objetos Peligrosos.\n\n"
        mensaje_inicial += "1. Cargue una imagen de rayos X de equipaje\n"
        mensaje_inicial += "2. Haga clic en 'Detectar Objetos' para analizar\n"
        mensaje_inicial += "3. Consulte al asistente sobre normativa de objetos peligrosos\n\n"
        mensaje_inicial += "El sistema detectará automáticamente armas, cuchillos, líquidos y otros objetos peligrosos."
        
        self.texto_resultados.insert(tk.END, mensaje_inicial)
        self.texto_resultados.config(state=tk.DISABLED)
        
        mensaje_asistente = "Bienvenido al Asistente de Normativa.\n\n"
        mensaje_asistente += "Puede preguntar sobre:\n"
        mensaje_asistente += "- Armas y armas de fuego\n"
        mensaje_asistente += "- Cuchillos y objetos cortantes\n"
        mensaje_asistente += "- Líquidos y geles\n"
        mensaje_asistente += "- Explosivos\n"
        mensaje_asistente += "- Baterías y objetos restringidos\n\n"
        mensaje_asistente += "Escriba su pregunta y presione Enter o haga clic en 'Consultar'."
        
        self.texto_asistente.insert(tk.END, mensaje_asistente)
        self.texto_asistente.config(state=tk.DISABLED)
        
        # Barra de estado
        self.barra_estado = tk.Label(
            main_frame,
            text="Listo",
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg='#2b2b2b',
            fg='white'
        )
        self.barra_estado.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def _inicializar_detector(self):
        """Inicializa el detector en un hilo separado"""
        def inicializar():
            try:
                self.barra_estado.config(text="Inicializando detector de objetos...")
                self.detector = DetectorObjetosPeligrosos()
                self.barra_estado.config(text="Detector listo. Puede cargar una imagen.")
            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Error al inicializar el detector:\n{str(e)}\n\n"
                    "Asegúrese de tener instaladas todas las dependencias."
                )
                self.barra_estado.config(text="Error al inicializar detector")
        
        thread = threading.Thread(target=inicializar, daemon=True)
        thread.start()
    
    def _cargar_imagen(self):
        """Carga una imagen desde el sistema de archivos"""
        ruta = filedialog.askopenfilename(
            title="Seleccionar imagen de rayos X",
            filetypes=[
                ("Imágenes", "*.jpg *.jpeg *.png *.bmp *.gif"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if ruta:
            try:
                self.ruta_imagen_actual = ruta
                self.imagen_actual = Image.open(ruta)
                self._mostrar_imagen(self.imagen_actual)
                self.btn_detectar.config(state=tk.NORMAL)
                self.barra_estado.config(text=f"Imagen cargada: {os.path.basename(ruta)}")
                
                # Limpiar resultados anteriores
                self.texto_resultados.config(state=tk.NORMAL)
                self.texto_resultados.delete(1.0, tk.END)
                self.texto_resultados.insert(tk.END, f"Imagen cargada: {os.path.basename(ruta)}\n\n")
                self.texto_resultados.insert(tk.END, "Haga clic en 'Detectar Objetos' para analizar la imagen.")
                self.texto_resultados.config(state=tk.DISABLED)
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar la imagen:\n{str(e)}")
    
    def _mostrar_imagen(self, imagen):
        """Muestra una imagen en el canvas"""
        # Redimensionar imagen si es muy grande
        ancho_canvas = self.canvas.winfo_width() if self.canvas.winfo_width() > 1 else 600
        alto_canvas = self.canvas.winfo_height() if self.canvas.winfo_height() > 1 else 600
        
        ancho_img, alto_img = imagen.size
        ratio = min(ancho_canvas / ancho_img, alto_canvas / alto_img, 1.0)
        
        nuevo_ancho = int(ancho_img * ratio)
        nuevo_alto = int(alto_img * ratio)
        
        imagen_redimensionada = imagen.resize((nuevo_ancho, nuevo_alto), Image.Resampling.LANCZOS)
        self.imagen_tk = ImageTk.PhotoImage(imagen_redimensionada)
        
        # Actualizar canvas
        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0, 0, nuevo_ancho, nuevo_alto))
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.imagen_tk)
    
    def _detectar_objetos(self):
        """Detecta objetos peligrosos en la imagen cargada"""
        if not self.ruta_imagen_actual or not self.detector:
            messagebox.showwarning("Advertencia", "Por favor, cargue una imagen primero.")
            return
        
        def detectar():
            try:
                self.barra_estado.config(text="Detectando objetos... Por favor espere.")
                self.btn_detectar.config(state=tk.DISABLED)
                
                # Crear ruta temporal para imagen procesada
                ruta_salida = "temp_deteccion.jpg"
                
                # Detectar objetos
                resultados = self.detector.detectar_objetos(
                    self.ruta_imagen_actual,
                    ruta_salida,
                    mostrar_todo=False
                )
                
                # Cargar imagen procesada
                self.imagen_procesada = Image.open(ruta_salida)
                self._mostrar_imagen(self.imagen_procesada)
                
                # Mostrar resultados
                self._mostrar_resultados(resultados)
                
                self.barra_estado.config(text="Detección completada.")
                self.btn_detectar.config(state=tk.NORMAL)
                
            except Exception as e:
                messagebox.showerror("Error", f"Error durante la detección:\n{str(e)}")
                self.barra_estado.config(text="Error en la detección")
                self.btn_detectar.config(state=tk.NORMAL)
        
        thread = threading.Thread(target=detectar, daemon=True)
        thread.start()
    
    def _mostrar_resultados(self, resultados):
        """Muestra los resultados de la detección"""
        self.texto_resultados.config(state=tk.NORMAL)
        self.texto_resultados.delete(1.0, tk.END)
        
        # Encabezado
        self.texto_resultados.insert(tk.END, "=" * 60 + "\n")
        self.texto_resultados.insert(tk.END, "RESULTADOS DE DETECCIÓN\n")
        self.texto_resultados.insert(tk.END, "=" * 60 + "\n\n")
        
        # Resumen
        self.texto_resultados.insert(tk.END, f"Total de objetos detectados: {resultados['total_detectados']}\n")
        self.texto_resultados.insert(tk.END, f"Objetos peligrosos encontrados: {resultados['total_peligrosos']}\n\n")
        
        if resultados['total_peligrosos'] > 0:
            self.texto_resultados.insert(tk.END, "⚠️ ALERTA: OBJETOS PELIGROSOS DETECTADOS ⚠️\n\n")
            
            for i, obj in enumerate(resultados['objetos_peligrosos'], 1):
                self.texto_resultados.insert(tk.END, f"{i}. {obj['nombre'].upper()}\n")
                self.texto_resultados.insert(tk.END, f"   Probabilidad: {obj['probabilidad']:.2f}%\n")
                if obj['categoria']:
                    self.texto_resultados.insert(tk.END, f"   Categoría: {obj['categoria'].upper()}\n")
                self.texto_resultados.insert(tk.END, f"   Coordenadas: {obj['coordenadas']}\n")
                
                # Información del asistente
                info = self.asistente.obtener_info_objeto(obj['nombre'])
                self.texto_resultados.insert(tk.END, f"   Normativa: {info['categoria']}\n")
                self.texto_resultados.insert(tk.END, f"   Acción: {info['accion']}\n\n")
        else:
            self.texto_resultados.insert(tk.END, "✅ No se detectaron objetos peligrosos en la imagen.\n\n")
        
        # Mostrar todos los objetos detectados
        if resultados['todos_objetos']:
            self.texto_resultados.insert(tk.END, "\n" + "-" * 60 + "\n")
            self.texto_resultados.insert(tk.END, "TODOS LOS OBJETOS DETECTADOS:\n")
            self.texto_resultados.insert(tk.END, "-" * 60 + "\n\n")
            
            for i, obj in enumerate(resultados['todos_objetos'], 1):
                estado = "⚠️ PELIGROSO" if obj in resultados['objetos_peligrosos'] else "✓ Seguro"
                self.texto_resultados.insert(tk.END, f"{i}. {obj['nombre'].upper()} - {estado}\n")
                self.texto_resultados.insert(tk.END, f"   Probabilidad: {obj['probabilidad']:.2f}%\n\n")
        
        self.texto_resultados.config(state=tk.DISABLED)
    
    def _consultar_asistente(self):
        """Consulta al asistente de normativa"""
        consulta = self.entry_consulta.get().strip()
        
        if not consulta:
            messagebox.showwarning("Advertencia", "Por favor, escriba una consulta.")
            return
        
        # Obtener respuesta del asistente
        respuesta = self.asistente.consultar(consulta)
        
        # Mostrar respuesta
        self.texto_asistente.config(state=tk.NORMAL)
        self.texto_asistente.insert(tk.END, "\n" + "=" * 60 + "\n")
        self.texto_asistente.insert(tk.END, f"Consulta: {consulta}\n")
        self.texto_asistente.insert(tk.END, "=" * 60 + "\n")
        self.texto_asistente.insert(tk.END, respuesta + "\n")
        self.texto_asistente.see(tk.END)
        self.texto_asistente.config(state=tk.DISABLED)
        
        # Limpiar entrada
        self.entry_consulta.delete(0, tk.END)

def main():
    """Función principal"""
    root = tk.Tk()
    app = AppDeteccionObjetos(root)
    root.mainloop()

if __name__ == "__main__":
    main()

