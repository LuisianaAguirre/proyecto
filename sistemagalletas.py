import tkinter as tk
from tkinter import filedialog, messagebox
import time
import threading

class SistemaGalletas:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Horneo y Clasificación de Galletas")
        self.root.geometry("800x600")
        
        self.imagen_masa = None
        self.imagen_bandeja = None
        self.imagen_galletas_horneadas = None
        
        self.peso_masa = tk.DoubleVar()
        self.cantidad_galletas = tk.IntVar(value=0)
        
        self.bandeja_ancho = 0.0
        self.bandeja_alto = 0.0
        
        self.horno_tiempo = tk.IntVar()
        self.timer_thread = None
        self.temporizador_activo = False
        self.tiempo_restante = 0
        
        self.imperfecciones_encontradas = 0
        self.defectos_galletas = 0
        self.clasificacion_tamanos = {"Pequeña": 0, "Mediana": 0, "Grande": 0}
        
        self.setup_first_screen()

    def setup_first_screen(self):
        self.clear_window()
        
        tk.Label(self.root, text="Control de Calidad de Masa", font=("Arial", 16)).pack(pady=10)
        
        self.dough_img_label = tk.Label(self.root)
        self.dough_img_label.pack(pady=10)
        
        tk.Button(self.root, text="Cargar Imagen de Masa", command=self.load_dough_image).pack(pady=5)
        
        tk.Label(self.root, text="Peso de la Masa (gramos):").pack()
        tk.Entry(self.root, textvariable=self.peso_masa).pack(pady=5)
        
        tk.Label(self.root, text="Cantidad de Galletas:").pack()
        tk.Entry(self.root, textvariable=self.cantidad_galletas).pack(pady=5)
        
        tk.Button(self.root, text="Buscar Imperfecciones", command=self.search_imperfections).pack(pady=5)
        
        tk.Button(self.root, text="Siguiente", command=self.next_to_second_screen).pack(pady=10)

    def load_dough_image(self):
        self.imagen_masa = filedialog.askopenfilename(title="Seleccionar Imagen de Masa", filetypes=[("Image files", "*.jpg *.png")])
        if self.imagen_masa:
            try:
                from PIL import Image, ImageTk
                img = Image.open(self.imagen_masa).resize((300, 200))
                img_tk = ImageTk.PhotoImage(img)
                self.dough_img_label.config(image=img_tk)
                self.dough_img_label.image = img_tk
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")

    def search_imperfections(self):
        if not self.imagen_masa:
            messagebox.showerror("Error", "Carga una imagen de masa primero.")
            return
        
        # ACA IRIA ANALISIS
        self.imperfecciones_encontradas = 2  # FALSO
        messagebox.showinfo("Análisis de Masa", f"Se detectaron {self.imperfecciones_encontradas} imperfecciones (basura, manchas irregulares).")

    def next_to_second_screen(self):
        if self.peso_masa.get() <= 0 or self.cantidad_galletas.get() <= 0:
            messagebox.showerror("Error", "Ingresa un peso y cantidad de galletas válidos.")
            return
        self.setup_second_screen()

    def setup_second_screen(self):
        self.clear_window()
        
        tk.Label(self.root, text="Metrología y Distribución de Bandeja", font=("Arial", 16)).pack(pady=10)
        
        self.tray_img_label = tk.Label(self.root)
        self.tray_img_label.pack(pady=10)
        
        tk.Button(self.root, text="Cargar Imagen de Bandeja", command=self.load_tray_image).pack(pady=5)
        
        self.size_label = tk.Label(self.root, text="Tamaño calculado: N/A")
        self.size_label.pack(pady=5)
        
        self.suggestion_label = tk.Label(self.root, text="")
        self.suggestion_label.pack(pady=10)
        
        tk.Button(self.root, text="Analizar y Mostrar Distribución", command=self.analyze_and_show_distribution).pack(pady=5)
        
        tk.Button(self.root, text="Siguiente", command=self.next_to_timer_screen).pack(pady=10)

    def load_tray_image(self):
        self.imagen_bandeja = filedialog.askopenfilename(title="Seleccionar Imagen de Bandeja", filetypes=[("Image files", "*.jpg *.png")])
        if self.imagen_bandeja:
            try:
                from PIL import Image, ImageTk
                img = Image.open(self.imagen_bandeja).resize((300, 200))
                img_tk = ImageTk.PhotoImage(img)
                self.tray_img_label.config(image=img_tk)
                self.tray_img_label.image = img_tk
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")

    def analyze_and_show_distribution(self):
        if not self.imagen_bandeja:
            messagebox.showerror("Error", "Carga una imagen de bandeja primero.")
            return
        
        # SEGUNDO ANALISIS
        self.bandeja_ancho = 41.5  # FALSO
        self.bandeja_alto = 28.5   # FALSO
        self.size_label.config(text=f"Tamaño calculado: {self.bandeja_ancho:.2f} cm ancho x {self.bandeja_alto:.2f} cm alto")
        
        num_cookies = self.cantidad_galletas.get()
        max_cookies = 60  # MAXIMO PROPUESTO FALSO
        if num_cookies > max_cookies:
            messagebox.showwarning("Advertencia", f"La cantidad solicitada ({num_cookies}) excede el máximo posible ({max_cookies}). Usando máximo.")
            num_cookies = max_cookies
        
        if num_cookies > 0:
            weight_per_cookie = self.peso_masa.get() / num_cookies
            suggestion = f"Distribución: {num_cookies} unidades de {weight_per_cookie:.2f} gramos cada una."
            self.suggestion_label.config(text=suggestion)
            messagebox.showinfo("Distribución", suggestion)

    def next_to_timer_screen(self):
        if self.bandeja_ancho <= 0:
            messagebox.showerror("Error", "Analiza la bandeja primero para medirla.")
            return
        self.setup_timer_screen()

    def setup_timer_screen(self):
        self.clear_window()
        
        tk.Label(self.root, text="Cronómetro de Cocción", font=("Arial", 16)).pack(pady=10)
        
        tk.Label(self.root, text="Tiempo de Cocción (minutos):").pack()
        tk.Entry(self.root, textvariable=self.horno_tiempo).pack(pady=5)
        
        tk.Button(self.root, text="Iniciar Cronómetro", command=self.start_timer).pack(pady=5)
        tk.Button(self.root, text="Reset", command=self.reset_timer).pack(pady=5)
        
        self.timer_label = tk.Label(self.root, text="00:00", font=("Arial", 24))
        self.timer_label.pack(pady=10)
        
        tk.Button(self.root, text="Siguiente", command=self.next_to_baked_quality_screen).pack(pady=10)

    def start_timer(self):
        if self.horno_tiempo.get() <= 0:
            messagebox.showerror("Error", "Ingresa un tiempo válido en minutos.")
            return
        self.tiempo_restante = self.horno_tiempo.get() * 60
        self.temporizador_activo = True
        self.timer_thread = threading.Thread(target=self.run_timer)
        self.timer_thread.start()

    def run_timer(self):
        while self.tiempo_restante > 0 and self.temporizador_activo:
            mins, secs = divmod(self.tiempo_restante, 60)
            self.timer_label.config(text=f"{mins:02d}:{secs:02d}")
            time.sleep(1)
            self.tiempo_restante -= 1
        if self.tiempo_restante == 0:
            messagebox.showinfo("Alerta", "¡Tiempo de cocción completado!")
        self.temporizador_activo = False

    def reset_timer(self):
        self.temporizador_activo = False
        if self.timer_thread and self.timer_thread.is_alive():
            self.timer_thread.join()
        self.tiempo_restante = 0
        self.timer_label.config(text="00:00")

    def next_to_baked_quality_screen(self):
        if self.horno_tiempo.get() <= 0:
            messagebox.showerror("Error", "Ingresa un tiempo válido en minutos.")
            return
        self.setup_baked_quality_screen()

    def setup_baked_quality_screen(self):
        self.clear_window()
        
        tk.Label(self.root, text="Control de Calidad de Galletas Horneadas", font=("Arial", 16)).pack(pady=10)
        
        self.baked_img_label = tk.Label(self.root)
        self.baked_img_label.pack(pady=10)
        
        tk.Button(self.root, text="Cargar Imagen de Galletas Horneadas", command=self.load_baked_image).pack(pady=5)
        
        tk.Button(self.root, text="Analizar Defectos", command=self.analyze_baked_defects).pack(pady=5)
        
        tk.Button(self.root, text="Siguiente", command=self.next_to_size_classification_screen).pack(pady=10)

    def load_baked_image(self):
        self.imagen_galletas_horneadas = filedialog.askopenfilename(title="Seleccionar Imagen de Galletas Horneadas", filetypes=[("Image files", "*.jpg *.png")])
        if self.imagen_galletas_horneadas:
            try:
                from PIL import Image, ImageTk
                img = Image.open(self.imagen_galletas_horneadas).resize((300, 200))
                img_tk = ImageTk.PhotoImage(img)
                self.baked_img_label.config(image=img_tk)
                self.baked_img_label.image = img_tk
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")

    def analyze_baked_defects(self):
        if not self.imagen_galletas_horneadas:
            messagebox.showerror("Error", "Carga una imagen de galletas horneadas primero.")
            return
        
        # ACA IRIA ANALISIS 3
        self.defectos_galletas = 3  # FALSO
        messagebox.showinfo("Análisis de Galletas", f"Se detectaron {self.defectos_galletas} defectos (pálidas, quemadas o quebradas).")

    def next_to_size_classification_screen(self):
        if not self.imagen_galletas_horneadas:
            messagebox.showerror("Error", "Carga una imagen de galletas horneadas primero.")
            return
        self.setup_size_classification_screen()

    def setup_size_classification_screen(self):
        self.clear_window()
        
        tk.Label(self.root, text="Clasificación por Tamaño de Galletas", font=("Arial", 16)).pack(pady=10)
        
        self.size_img_label = tk.Label(self.root)
        self.size_img_label.pack(pady=10)
        
        tk.Button(self.root, text="Cargar Imagen de Galletas", command=self.load_size_image).pack(pady=5)
        
        tk.Button(self.root, text="Clasificar por Tamaño", command=self.classify_cookies_by_size).pack(pady=5)
        
        tk.Button(self.root, text="Finalizar", command=self.root.quit).pack(pady=10)

    def load_size_image(self):
        self.imagen_galletas_horneadas = filedialog.askopenfilename(title="Seleccionar Imagen de Galletas", filetypes=[("Image files", "*.jpg *.png")])
        if self.imagen_galletas_horneadas:
            try:
                from PIL import Image, ImageTk
                img = Image.open(self.imagen_galletas_horneadas).resize((300, 200))
                img_tk = ImageTk.PhotoImage(img)
                self.size_img_label.config(image=img_tk)
                self.size_img_label.image = img_tk
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")

    def classify_cookies_by_size(self):
        if not self.imagen_galletas_horneadas:
            messagebox.showerror("Error", "Carga una imagen de galletas primero.")
            return
        
        # ACA IRIA CLASIFICACION 4
        self.clasificacion_tamanos = {"Pequeña": 2, "Mediana": 3, "Grande": 1}  # VALORES FALSOS
        messagebox.showinfo("Clasificación por Tamaño", f"Pequeñas: {self.clasificacion_tamanos['Pequeña']}, Medianas: {self.clasificacion_tamanos['Mediana']}, Grandes: {self.clasificacion_tamanos['Grande']}")

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaGalletas(root)
    root.mainloop()