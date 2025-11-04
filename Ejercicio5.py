import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext

class LectorArchivo:
    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo
        
    def leer_contenido_linea_por_linea(self):
        try:
            with open(self.ruta_archivo, 'r', encoding='utf-8') as archivo:
                contenido = archivo.read()
                return contenido
        except FileNotFoundError:
            return f"Error: El archivo no fue encontrado en la ruta:\n{self.ruta_archivo}"
        except Exception as e:
            return f"Ocurrió un error inesperado al leer el archivo:\n{e}"
        
class InterfazVisorArchivos:

    def __init__(self, master):
        self.master = master
        master.title("Visor de Archivos")
        master.geometry("400x500")
        master.minsize(300, 350)

        self.label_titulo = ttk.Label(
            master, 
            text="Contenido del archivo de texto", 
            font=("Helvetica", 12)
        )
        self.label_titulo.pack(pady=(10, 5))
        frame_texto = ttk.Frame(master, borderwidth=1, relief="solid")
        frame_texto.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)
        
        self.texto_visor = scrolledtext.ScrolledText(
            frame_texto, 
            wrap=tk.WORD, 
            state='disabled',
            borderwidth=0,
            highlightthickness=0
        )
        self.texto_visor.pack(fill=tk.BOTH, expand=True)
        
        self.frame_botones = ttk.Frame(master)
        self.frame_botones.pack(pady=10)
        
        self.boton_mostrar = ttk.Button(
            self.frame_botones,
            text="Mostrar",
            command=self.mostrar_contenido
        )
        self.boton_mostrar.pack(side=tk.LEFT, padx=10)
        
        self.boton_limpiar = ttk.Button(
            self.frame_botones,
            text="Limpiar",
            command=self.limpiar_contenido
        )
        self.boton_limpiar.pack(side=tk.LEFT, padx=10)

    def mostrar_contenido(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar un archivo de texto",
            filetypes=(("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*"))
        )
        
        if not ruta: 
            return
        
        lector = LectorArchivo(ruta)
        contenido = lector.leer_contenido_linea_por_linea()
        self.texto_visor.config(state='normal')
        self.texto_visor.delete('1.0', tk.END)
        self.texto_visor.insert(tk.END, contenido)
        self.texto_visor.config(state='disabled')

    def limpiar_contenido(self):
        self.texto_visor.config(state='normal')
        self.texto_visor.delete('1.0', tk.END)
        self.texto_visor.config(state='disabled')

def main():
    root = tk.Tk()
    app = InterfazVisorArchivos(root)
    root.mainloop()
main()