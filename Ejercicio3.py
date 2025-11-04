import math
import tkinter as tk
from tkinter import messagebox
class CalculosNumericos:
    def __init__ (self,num):
        self._num = (num)

    def _validar_numero(self):
        if not str(self._num).strip():
            raise ValueError("Debe ingresar un valor numérico.")
        try:
            self._num = float(self._num)
        except ValueError:
            raise ValueError("Debe ingresar un valor numérico.")
    
    def calcular_log(self):
        try:
            self._validar_numero()
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return None
        try:
            self.num= math.log(self._num)
            return self.num
        except ValueError:
            messagebox.showerror("Error","Para calcular el logaritmo debe ingresar un número positivo")
    def calcular_raiz(self):
        try:
            self._validar_numero()
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return None
        try:
            self.num = math.sqrt(self._num)
            return self.num
        except ValueError:
            messagebox.showerror("Error","Para calcular la raíz debe ingrsar un número mayor o igual 0")
    
class Ventana_principal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cálculos númericos")
        self.root.geometry("260x150")
        self.root.resizable(False,False)
        self.inicio()

    def inicio(self):
        self.nums = []
        frame = tk.Frame(self.root, padx=5, pady=10)
        frame.grid(row=0, column=0)
        tk.Label(frame, text="Número:").grid(row=0, column=0, sticky="e", pady=5, padx=0)
        entrada = tk.Entry(frame, width=25)
        entrada.grid(row=0, column=1, padx=5, pady=5)
        self.nums.append(entrada)
        
        self.resultado_log = tk.StringVar()
        self.resultado_raiz = tk.StringVar()

        tk.Label(frame, text="Logaritmo:").grid(row=1, column=0, sticky="e", pady=5, padx=0)
        tk.Label(frame, textvariable=self.resultado_log, width=19, font=("Arial", 10), relief="sunken", anchor="w").grid(row=1, column=1, padx=0, pady=5)
        tk.Label(frame, text="Raiz:").grid(row=2, column=0, sticky="e", pady=5, padx=0)
        tk.Label(frame, textvariable=self.resultado_raiz, width=19, font=("Arial", 10), relief="sunken", anchor="w").grid(row=2, column=1, padx=0, pady=5)
        
        boton_frame = tk.Frame(frame)
        boton_frame.grid(row=3, column=0, columnspan=2, pady=10)
        tk.Button(boton_frame, text="Calcular", width=10, command=self.calcular).pack(side="left", padx=5)
        tk.Button(boton_frame, text="Limpiar", width=10, command=self.limpiar).pack(side="left", padx=5)

    def calcular(self):
            num = [e.get() for e in self.nums]
            num = num[0]
            calculo = CalculosNumericos(num)
            resultado_log = calculo.calcular_log()
            if resultado_log is not None:
                self.resultado_log.set(f"{resultado_log:.4f}")
            else:
                self.resultado_log.set("Error")
            resultado_raiz = calculo.calcular_raiz()
            if resultado_raiz is not None:
                self.resultado_raiz.set(f"{resultado_raiz:.4f}")
            else:
                self.resultado_raiz.set("Error")

    def limpiar(self):
        for e in self.nums:
            e.delete(0, tk.END)
        self.resultado_log.set("")
        self.resultado_raiz.set("")

    def mostrar(self):
        self.root.mainloop()


class Principal:
    @staticmethod
    def main():
        app = Ventana_principal()
        app.mostrar()

if __name__ == "__main__":
    Principal.main()
    