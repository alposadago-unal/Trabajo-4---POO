import tkinter as tk
from tkinter import ttk, messagebox

class IllegalArgumentException(Exception):
    pass

class Vendedor:

    def __init__(self, nombre: str, apellidos: str, edad: int):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    def imprimir(self):
        return f"Vendedor: {self.nombre} {self.apellidos}\nEdad: {self.edad} años"

    @staticmethod
    def verificar_edad(edad: int):
        if edad < 0 or edad > 120:
            raise IllegalArgumentException("La edad no puede ser negativa ni mayor a 120.")
        if edad < 18:
            raise IllegalArgumentException("El vendedor debe ser mayor de 18 años.")
        return True

class VendedorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Registro de Vendedor")
        self.root.geometry("400x350")
        self.root.resizable(False, False)

        titulo = ttk.Label(root, text="Registro de Vendedor", font=("Segoe UI", 14, "bold"))
        titulo.pack(pady=15)

        frame = ttk.Frame(root)
        frame.pack(pady=10)

        ttk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        self.entry_nombre = ttk.Entry(frame, width=25)
        self.entry_nombre.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Apellidos:").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        self.entry_apellidos = ttk.Entry(frame, width=25)
        self.entry_apellidos.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Edad:").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        self.entry_edad = ttk.Entry(frame, width=25)
        self.entry_edad.grid(row=2, column=1, pady=5)

        frame_botones = ttk.Frame(root)
        frame_botones.pack(pady=15)

        self.btn_registrar = ttk.Button(frame_botones, text="Registrar Vendedor", command=self.registrar_vendedor)
        self.btn_registrar.grid(row=0, column=0, padx=15)

        self.btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar)
        self.btn_limpiar.grid(row=0, column=1, padx=15)

        ttk.Label(root, text="Resultado:", font=("Segoe UI", 10, "bold")).pack(pady=5)

        self.texto_resultado = tk.Text(root, height=4, width=45, state="disabled", wrap="word")
        self.texto_resultado.pack(pady=5)

    def registrar_vendedor(self):
        nombre = self.entry_nombre.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        edad_str = self.entry_edad.get().strip()

        self.texto_resultado.config(state="normal")
        self.texto_resultado.delete(1.0, tk.END)

        try:
            if not nombre or not apellidos or not edad_str:
                raise IllegalArgumentException("Todos los campos son obligatorios.")

            edad = int(edad_str)
            Vendedor.verificar_edad(edad)

            vendedor = Vendedor(nombre, apellidos, edad)
            resultado = vendedor.imprimir()

            self.texto_resultado.insert(tk.END, resultado)
            self.texto_resultado.config(state="disabled")

            messagebox.showinfo("Registro exitoso", "El vendedor fue registrado correctamente.")

        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un número entero.")
        except IllegalArgumentException as e:
            messagebox.showwarning("Advertencia", str(e))
        except Exception as e:
            messagebox.showerror("Error inesperado", str(e))
        finally:
            print("Ejecución finalizada del bloque try")

    def limpiar(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)
        self.entry_edad.delete(0, tk.END)
        self.texto_resultado.config(state="normal")
        self.texto_resultado.delete(1.0, tk.END)
        self.texto_resultado.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = VendedorApp(root)
    root.mainloop()
