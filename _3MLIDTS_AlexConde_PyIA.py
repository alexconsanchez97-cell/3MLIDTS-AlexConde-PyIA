import tkinter as tk
from tkinter import messagebox, PhotoImage

# Ventana principal
ventana = tk.Tk()
ventana.title("🌡️ Conversor de Temperatura")
ventana.geometry("565x800") 

# Imagen de fondo
try:
    fondo = PhotoImage(file="lol.png") 
    fondo_label = tk.Label(ventana, image=fondo)
    fondo_label.place(x=0, y=0, relwidth=1, relheight=1)
except:
    print("No se encontró la imagen de fondo")

# Función para aplicar color y emoji según temperatura en Celsius
def actualizar_colores_labels(ce):
    if ce < 20:
        color = "#00BFFF"  # Azul frío
       
    elif ce < 30:
        color = "#FFD700"  # amarillo cálido
     
    elif ce > 30:
        color = "#ffa500"  # Amarillo cálido
    
    else:
        color = "#FF4500"  # Rojo caliente
  

    lbCelsius.config(bg=color, text=f"Celsius ")
    lbFarenheit.config(bg=color, text=f"Farenheit ")
    lbKelvin.config(bg=color, text=f"Kelvin")
# Marcar error visual
def marcar_error(entry):
    entry.configure(bg="#FFB6C1")  # Rosa claro

# Función principal de cálculo
def Calcular_temps():
   
    if tbCelsius.get() or tbFarenheit.get() or tbKelvin.get():
        try:
            if tbCelsius.get():
                ce = float(tbCelsius.get())
                fa = (ce * 9/5) + 32
                ke = ce + 273.15
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
                actualizar_colores_labels(ce)
            elif tbFarenheit.get():
                fa = float(tbFarenheit.get())
                ce = (fa - 32) * 5/9
                ke = ce + 273.15
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str(round(ce, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
                actualizar_colores_labels(ce)
            elif tbKelvin.get():
                ke = float(tbKelvin.get())
                ce = ke - 273.15
                fa = (ce * 9/5) + 32
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str(round(ce, 2)))
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
                actualizar_colores_labels(ce)
        except ValueError:
            if tbCelsius.get():
                marcar_error(tbCelsius)
            elif tbFarenheit.get():
                marcar_error(tbFarenheit)
            elif tbKelvin.get():
                marcar_error(tbKelvin)
            messagebox.showinfo("Error", "❌ Ingrese valores válidos")
    else:
        messagebox.showinfo("Advertencia", "⚠️ No se puede dejar en blanco")

# Función para limpiar campos
def Limpiar():
    tbCelsius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    tbCelsius.configure(bg="white")
    tbFarenheit.configure(bg="white")
    tbKelvin.configure(bg="white")
    lbCelsius.config(bg="white", text="Celsius:")
    lbFarenheit.config(bg="white", text="Farenheit:")
    lbKelvin.config(bg="white", text="Kelvin:")
    ventana.configure(bg="SystemButtonFace")
    messagebox.showinfo("Limpiar", "🧹 Se borraron los valores")

# Etiquetas
lbCelsius = tk.Label(ventana, text="Celsius:", bg="white")
lbCelsius.grid(row=0, column=0, padx=10, pady=10)
lbFarenheit = tk.Label(ventana, text="Farenheit:", bg="white")
lbFarenheit.grid(row=1, column=0, padx=10, pady=10)
lbKelvin = tk.Label(ventana, text="Kelvin:", bg="white")
lbKelvin.grid(row=2, column=0, padx=10, pady=10)

# Entradas
tbCelsius = tk.Entry(ventana)
tbFarenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)
tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFarenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = tk.Button(ventana, text="🔄 Calcular", command=Calcular_temps)
btnLimpiar = tk.Button(ventana, text="🧹 Limpiar", command=Limpiar)
btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, columnspan=2, pady=10)

ventana.mainloop()

