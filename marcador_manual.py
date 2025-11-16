"""
Sistema de marcado manual para retroalimentación
Permite al usuario marcar objetos que el sistema no detectó correctamente
"""

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageDraw
import json
import os
from datetime import datetime

def log(mensaje, nivel="INFO"):
    """Función de logging"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{nivel}] {mensaje}", flush=True)

class MarcadorManual:
    """
    Interfaz para marcar objetos manualmente cuando el sistema falla
    """
    
    def __init__(self, ruta_imagen, callback=None):
        """
        Inicializa el marcador manual
        
        Args:
            ruta_imagen: Ruta a la imagen a marcar
            callback: Función a llamar cuando se guardan las anotaciones
        """
        self.ruta_imagen = ruta_imagen
        self.callback = callback
        self.anotaciones = []
        self.rectangulo_inicio = None
        self.rectangulo_actual = None
        self.dibujando = False
        
        # Crear ventana
        self.root = tk.Toplevel()
        self.root.title("Marcar Objetos Manualmente - Retroalimentación")
        self.root.geometry("1000x700")
        
        # Cargar imagen
        self.imagen_original = Image.open(ruta_imagen)
        self.imagen_dibujo = self.imagen_original.copy()
        self.imagen_tk = None
        
        # Frame principal
        frame_principal = tk.Frame(self.root)
        frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de instrucciones
        frame_instrucciones = tk.Frame(frame_principal, bg="#f0f0f0", relief=tk.RAISED, bd=2)
        frame_instrucciones.pack(fill=tk.X, pady=(0, 10))
        
        instrucciones = tk.Label(
            frame_instrucciones,
            text="INSTRUCCIONES: Arrastra el mouse para marcar objetos que el sistema no detectó.\n"
                 "Haz clic y arrastra para crear un recuadro, luego selecciona el tipo de objeto.",
            bg="#f0f0f0",
            font=("Arial", 10),
            justify=tk.LEFT
        )
        instrucciones.pack(padx=10, pady=5)
        
        # Canvas para la imagen
        self.canvas = tk.Canvas(frame_principal, bg="gray", cursor="crosshair")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Frame de controles
        frame_controles = tk.Frame(frame_principal)
        frame_controles.pack(fill=tk.X, pady=(10, 0))
        
        # Botón para seleccionar tipo de objeto
        tk.Label(frame_controles, text="Tipo de objeto:", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.tipo_var = tk.StringVar(value="arma")
        tipos = [
            ("Arma de fuego", "arma"),
            ("Arma blanca (cuchillo)", "arma blanca"),
            ("Líquido/Botella", "líquido"),
            ("Otro objeto peligroso", "revisar")
        ]
        
        for texto, valor in tipos:
            tk.Radiobutton(
                frame_controles,
                text=texto,
                variable=self.tipo_var,
                value=valor,
                font=("Arial", 9)
            ).pack(side=tk.LEFT, padx=5)
        
        # Botones
        frame_botones = tk.Frame(frame_controles)
        frame_botones.pack(side=tk.RIGHT, padx=10)
        
        btn_eliminar = tk.Button(
            frame_botones,
            text="Eliminar Último",
            command=self._eliminar_ultimo,
            bg="#ff6b6b",
            fg="white",
            font=("Arial", 9, "bold")
        )
        btn_eliminar.pack(side=tk.LEFT, padx=5)
        
        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar Todo",
            command=self._limpiar_todo,
            bg="#ffa500",
            fg="white",
            font=("Arial", 9, "bold")
        )
        btn_limpiar.pack(side=tk.LEFT, padx=5)
        
        btn_guardar = tk.Button(
            frame_botones,
            text="Guardar y Aplicar",
            command=self._guardar_anotaciones,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 9, "bold")
        )
        btn_guardar.pack(side=tk.LEFT, padx=5)
        
        btn_cancelar = tk.Button(
            frame_botones,
            text="Cancelar",
            command=self.root.destroy,
            bg="#666",
            fg="white",
            font=("Arial", 9)
        )
        btn_cancelar.pack(side=tk.LEFT, padx=5)
        
        # Lista de anotaciones
        frame_lista = tk.Frame(frame_principal)
        frame_lista.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(frame_lista, text="Objetos marcados:", font=("Arial", 9, "bold")).pack(anchor=tk.W)
        
        self.lista_anotaciones = tk.Listbox(frame_lista, height=3, font=("Arial", 8))
        self.lista_anotaciones.pack(fill=tk.X)
        
        # Eventos del canvas
        self.canvas.bind("<Button-1>", self._iniciar_dibujo)
        self.canvas.bind("<B1-Motion>", self._dibujar_rectangulo)
        self.canvas.bind("<ButtonRelease-1>", self._finalizar_dibujo)
        
        # Mostrar imagen
        self._actualizar_imagen()
        
        log("Marcador manual iniciado")
    
    def _actualizar_imagen(self):
        """Actualiza la imagen en el canvas"""
        # Redimensionar imagen para que quepa en el canvas
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            self.root.after(100, self._actualizar_imagen)
            return
        
        # Calcular tamaño manteniendo aspecto
        img_width, img_height = self.imagen_dibujo.size
        ratio = min(canvas_width / img_width, canvas_height / img_height)
        
        if ratio < 1:
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)
            imagen_redimensionada = self.imagen_dibujo.resize((new_width, new_height), Image.Resampling.LANCZOS)
        else:
            imagen_redimensionada = self.imagen_dibujo
            new_width, new_height = img_width, img_height
        
        self.imagen_tk = ImageTk.PhotoImage(imagen_redimensionada)
        self.canvas.delete("all")
        self.canvas.create_image(canvas_width // 2, canvas_height // 2, image=self.imagen_tk, anchor=tk.CENTER)
        
        # Guardar factor de escala
        self.escala_x = img_width / new_width if new_width > 0 else 1
        self.escala_y = img_height / new_height if new_height > 0 else 1
        self.offset_x = (canvas_width - new_width) // 2
        self.offset_y = (canvas_height - new_height) // 2
        
        # Redibujar rectángulos existentes
        self._redibujar_rectangulos()
    
    def _iniciar_dibujo(self, event):
        """Inicia el dibujo de un rectángulo"""
        self.dibujando = True
        x = event.x - self.offset_x
        y = event.y - self.offset_y
        self.rectangulo_inicio = (x, y)
        self.rectangulo_actual = None
    
    def _dibujar_rectangulo(self, event):
        """Dibuja el rectángulo mientras se arrastra"""
        if not self.dibujando or not self.rectangulo_inicio:
            return
        
        x = event.x - self.offset_x
        y = event.y - self.offset_y
        
        # Eliminar rectángulo temporal anterior
        if self.rectangulo_actual:
            self.canvas.delete(self.rectangulo_actual)
        
        # Dibujar nuevo rectángulo temporal
        x1, y1 = self.rectangulo_inicio
        self.rectangulo_actual = self.canvas.create_rectangle(
            x1 + self.offset_x, y1 + self.offset_y,
            x + self.offset_x, y + self.offset_y,
            outline="yellow", width=2, dash=(5, 5)
        )
    
    def _finalizar_dibujo(self, event):
        """Finaliza el dibujo y crea la anotación"""
        if not self.dibujando or not self.rectangulo_inicio:
            return
        
        x = event.x - self.offset_x
        y = event.y - self.offset_y
        x1, y1 = self.rectangulo_inicio
        
        # Verificar que el rectángulo tenga un tamaño mínimo
        if abs(x - x1) < 10 or abs(y - y1) < 10:
            self.dibujando = False
            if self.rectangulo_actual:
                self.canvas.delete(self.rectangulo_actual)
            return
        
        # Convertir coordenadas a la imagen original
        x1_orig = int(min(x1, x) * self.escala_x)
        y1_orig = int(min(y1, y) * self.escala_y)
        x2_orig = int(max(x1, x) * self.escala_x)
        y2_orig = int(max(y1, y) * self.escala_y)
        
        # Asegurar que estén dentro de la imagen
        img_width, img_height = self.imagen_original.size
        x1_orig = max(0, min(x1_orig, img_width))
        y1_orig = max(0, min(y1_orig, img_height))
        x2_orig = max(0, min(x2_orig, img_width))
        y2_orig = max(0, min(y2_orig, img_height))
        
        # Crear anotación
        tipo = self.tipo_var.get()
        anotacion = {
            'coordenadas': [x1_orig, y1_orig, x2_orig, y2_orig],
            'categoria': tipo,
            'nombre': tipo,
            'probabilidad': 100.0,  # 100% porque el usuario lo marcó
            'marcado_manual': True,
            'timestamp': datetime.now().isoformat()
        }
        
        self.anotaciones.append(anotacion)
        
        # Actualizar lista
        self._actualizar_lista()
        
        # Redibujar
        self._redibujar_rectangulos()
        
        self.dibujando = False
        if self.rectangulo_actual:
            self.canvas.delete(self.rectangulo_actual)
        
        log(f"Objeto marcado manualmente: {tipo} en ({x1_orig}, {y1_orig}, {x2_orig}, {y2_orig})")
    
    def _redibujar_rectangulos(self):
        """Redibuja todos los rectángulos marcados"""
        # Limpiar rectángulos anteriores
        for item in self.canvas.find_all():
            if self.canvas.type(item) == "rectangle" and item != self.rectangulo_actual:
                tags = self.canvas.gettags(item)
                if "anotacion" in tags:
                    self.canvas.delete(item)
        
        # Dibujar anotaciones
        for i, anotacion in enumerate(self.anotaciones):
            coords = anotacion['coordenadas']
            categoria = anotacion['categoria']
            
            # Convertir a coordenadas del canvas
            x1 = coords[0] / self.escala_x + self.offset_x
            y1 = coords[1] / self.escala_y + self.offset_y
            x2 = coords[2] / self.escala_x + self.offset_x
            y2 = coords[3] / self.escala_y + self.offset_y
            
            # Color según categoría
            if categoria == 'arma':
                color = "red"
            elif categoria == 'arma blanca':
                color = "orange"
            elif categoria == 'líquido':
                color = "yellow"
            else:
                color = "blue"
            
            # Dibujar rectángulo
            rect = self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline=color, width=3,
                tags=("anotacion", f"anotacion_{i}")
            )
            
            # Texto
            texto = f"{categoria.upper()}: {anotacion['nombre']}"
            self.canvas.create_text(
                x1, y1 - 15,
                text=texto,
                fill=color,
                anchor=tk.W,
                font=("Arial", 10, "bold"),
                tags=("anotacion", f"anotacion_{i}")
            )
    
    def _actualizar_lista(self):
        """Actualiza la lista de anotaciones"""
        self.lista_anotaciones.delete(0, tk.END)
        for i, anotacion in enumerate(self.anotaciones, 1):
            texto = f"{i}. {anotacion['categoria'].upper()}: {anotacion['nombre']} ({anotacion['coordenadas']})"
            self.lista_anotaciones.insert(tk.END, texto)
    
    def _eliminar_ultimo(self):
        """Elimina la última anotación"""
        if self.anotaciones:
            self.anotaciones.pop()
            self._actualizar_lista()
            self._redibujar_rectangulos()
            log("Última anotación eliminada")
    
    def _limpiar_todo(self):
        """Limpia todas las anotaciones"""
        if self.anotaciones:
            respuesta = messagebox.askyesno("Confirmar", "¿Eliminar todas las anotaciones?")
            if respuesta:
                self.anotaciones = []
                self._actualizar_lista()
                self._redibujar_rectangulos()
                log("Todas las anotaciones eliminadas")
    
    def _guardar_anotaciones(self):
        """Guarda las anotaciones y las aplica"""
        if not self.anotaciones:
            messagebox.showwarning("Advertencia", "No hay objetos marcados para guardar.")
            return
        
        # Guardar anotaciones en archivo JSON
        nombre_archivo = os.path.basename(self.ruta_imagen)
        nombre_sin_ext = os.path.splitext(nombre_archivo)[0]
        ruta_anotaciones = f"anotaciones_manuales/{nombre_sin_ext}_manual.json"
        
        os.makedirs("anotaciones_manuales", exist_ok=True)
        
        datos = {
            'imagen': self.ruta_imagen,
            'anotaciones': self.anotaciones,
            'fecha': datetime.now().isoformat(),
            'total_objetos': len(self.anotaciones)
        }
        
        with open(ruta_anotaciones, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
        
        log(f"Anotaciones guardadas: {ruta_anotaciones} ({len(self.anotaciones)} objetos)")
        
        # Actualizar estadísticas de aprendizaje
        try:
            from sistema_retroalimentacion import guardar_estadisticas_aprendizaje
            guardar_estadisticas_aprendizaje()
            log("Estadísticas de aprendizaje actualizadas")
        except Exception as e:
            log(f"Error al actualizar estadísticas: {e}", "ERROR")
        
        # Llamar callback si existe
        if self.callback:
            self.callback(self.anotaciones)
        
        messagebox.showinfo("Éxito", 
                           f"Se guardaron {len(self.anotaciones)} anotaciones manuales.\n\n"
                           f"✓ Anotaciones guardadas\n"
                           f"✓ Estadísticas actualizadas\n"
                           f"✓ El sistema aprenderá de estas correcciones\n\n"
                           f"En futuras detecciones, el sistema será más preciso.")
        
        self.root.destroy()

