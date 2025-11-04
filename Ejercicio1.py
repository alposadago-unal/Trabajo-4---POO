import tkinter as tk
from tkinter import messagebox, ttk

class DivisionApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Prueba de Excepciones - División")
        self.root.geometry("400x350")
        self.root.resizable(False, False)

        titulo = ttk.Label(root, text="Manejo de Excepciones", font=("Segoe UI", 13, "bold"))
        titulo.pack(pady=10)

        frame = ttk.Frame(root)
        frame.pack(pady=10)

        ttk.Label(frame, text="Numerador:").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        self.entry_num = ttk.Entry(frame, width=20)
        self.entry_num.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Denominador:").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        self.entry_den = ttk.Entry(frame, width=20)
        self.entry_den.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Resultado:").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        self.entry_res = ttk.Entry(frame, width=20, state="readonly")
        self.entry_res.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Texto:").grid(row=3, column=0, sticky="e", padx=10, pady=5)
        self.entry_texto = ttk.Entry(frame, width=20)
        self.entry_texto.grid(row=3, column=1, pady=5)

        frame_botones = ttk.Frame(root)
        frame_botones.pack(pady=10)

        self.btn_calcular = ttk.Button(frame_botones, text="Calcular", command=self.calcular)
        self.btn_calcular.grid(row=0, column=0, padx=15)

        self.btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar)
        self.btn_limpiar.grid(row=0, column=1, padx=15)

        self.label_estado = ttk.Label(root, text="", font=("Segoe UI", 10, "italic"))
        self.label_estado.pack(pady=10)

        self.label_texto_estado = ttk.Label(root, text="", font=("Segoe UI", 10))
        self.label_texto_estado.pack()

    def calcular(self):
        num_str = self.entry_num.get().strip()
        den_str = self.entry_den.get().strip()
        texto = self.entry_texto.get().strip()

        try:

            if num_str == "" or den_str == "":
                raise ValueError("Campos numéricos vacíos")

            num = float(num_str)
            den = float(den_str)

            resultado = num / den 

            self.entry_res.config(state="normal")
            self.entry_res.delete(0, tk.END)
            self.entry_res.insert(0, f"{resultado}")
            self.label_estado.config(text="División válida")

        except ZeroDivisionError:
            self.label_estado.config(text="División por cero")

        try:
            if texto == "":
                raise ValueError("Texto vacío")
            self.label_texto_estado.config(text=texto)    
            
        except Exception as e:
            self.label_texto_estado.config(text=f"texto vacio")

    def limpiar(self):
        self.entry_num.delete(0, tk.END)
        self.entry_den.delete(0, tk.END)
        self.entry_texto.delete(0, tk.END)
        self.entry_res.config(state="normal")
        self.entry_res.delete(0, tk.END)
        self.entry_res.config(state="readonly")
        self.label_estado.config(text="")
        self.label_texto_estado.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    app = DivisionApp(root)
    root.mainloop()
