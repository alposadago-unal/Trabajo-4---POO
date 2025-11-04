import tkinter as tk
from tkinter import messagebox


class Programador:
    def __init__(self, nombre, apellido):
        self._nombre = nombre
        self._apellido = apellido


class EquipoMaratonProgramacion:
    def __init__(self, nombre_equipo, universidad, lenguaje, capacidad=3):
        if nombre_equipo == "" or universidad == "" or lenguaje == "": ####De esta manera obligo al usuario a escribir datos para crear el equipo
            raise Exception("Todos los campos del equipo deben de estar llenos")
        else:
            self._nombre_equipo = nombre_equipo
            self._universidad = universidad
            self._lenguaje = lenguaje
            self._capacidad = capacidad
            self._programadores = []

    def equipo_lleno(self):
        return len(self._programadores) == self._capacidad

    def añadir_programador(self, programador):
        if self.equipo_lleno():
            raise Exception("El equipo ya está completo. No se pudo añadir el programador.")
        self._programadores.append(programador)

    def validar_campo(self, valor, campo):
        if not valor.strip():
            raise Exception(f"El {campo} no puede estar vacío.")
        if any(ch.isdigit() for ch in valor):
            raise Exception(f"El {campo} no puede contener dígitos.")
        if len(valor) >= 20:
            raise Exception(f"La longitud del {campo} debe ser menor a 20 caracteres.")


class Ventana_principal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Equipos Maratón de programación")
        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()
        ancho_ventana = 500
        alto_ventana = 370
        x = (ancho_pantalla // 2) - (ancho_ventana // 2)
        y = (alto_pantalla // 2) - (alto_ventana // 2)
        self.root.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")
        self.root.resizable(False,False)
        self.inicio()
    
    def inicio(self):
        self.entradas = []
        self.counter = 0
        for i, texto in enumerate(["Nombre del equipo:", "Universidad que representan:", "Lenguaje de programación que van a utilizar:"]):
            tk.Label(self.root, text=texto).grid(row=i, column=0, sticky="e", pady=5, padx=(10, 5))
            entrada = tk.Entry(self.root, width=35)
            entrada.grid(row=i, column=1, pady=5, padx=(0, 10))
            self.entradas.append(entrada)

            self.root.grid_columnconfigure(0, weight=0)
            self.root.grid_columnconfigure(1, weight=1)

        tk.Label(self.root, text="Datos de los integrantes del equipo:").grid(
            row=3, column=0, columnspan=2, pady=5)
        
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        fila_inicial = 4
        for integrante in range(3):
            for j, texto in enumerate(["Nombre del integrante:", "Apellido del integrante:"]):
                fila = fila_inicial + integrante * 2 + j
                tk.Label(self.root, text=texto).grid(row=fila, column=0, sticky="e", pady=5, padx=(10, 5))
                entrada = tk.Entry(self.root, width=35)
                entrada.grid(row=fila, column=1, pady=5, padx=(0, 10))
                self.entradas.append(entrada)

        
        frame_botones = tk.Frame(self.root)
        frame_botones.grid(row=10, column=0, columnspan=2, pady=10)
        tk.Button(frame_botones, text="Crear equipo", width=10, command=self.Crear_equipo).pack(side="left", padx=5)
        tk.Button(frame_botones,text="Limpiar", width=10,command=self.limpiar).pack(side="left", padx=5)


    def limpiar(self):
        for e in self.entradas:
            e.delete(0, tk.END)
    def Crear_equipo(self):
        try:
            nombre_equipo = self.entradas[0].get()
            universidad = self.entradas[1].get()
            lenguaje = self.entradas[2].get()
            self.equipo=EquipoMaratonProgramacion(nombre_equipo, universidad, lenguaje)
            for i in range(3, 9, 2):
                nombre = self.entradas[i].get()
                self.equipo.validar_campo(nombre, "nombre")

                apellido = self.entradas[i+1].get()
                self.equipo.validar_campo(apellido, "apellido")

                programador = Programador(nombre, apellido)
                self.equipo.añadir_programador(programador)

            messagebox.showinfo("Éxito", "Equipo creado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", str(e))


    def mostrar(self):
        self.root.mainloop()


class Principal:
    @staticmethod
    def main():
        app = Ventana_principal()
        app.mostrar()

if __name__ == "__main__":
    #EquipoMaratonProgramacion.main()
    Principal.main()
        
        
