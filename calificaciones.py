import tkinter as tk
from tkinter import ttk, messagebox
import json, os

ARCHIVO = "datos.json"

def cargar():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO) as f:
            return json.load(f)
    return {"registros": []}

def guardar():
    with open(ARCHIVO, "w") as f:
        json.dump(datos, f, indent=2)

datos = cargar()

ventana = tk.Tk()
ventana.title("Registro de Calificaciones")
ventana.geometry("600x450")
ventana.resizable(False, False)

tk.Label(ventana, text="Alumno:").grid(row=0, column=0, padx=10, pady=8, sticky="w")
entrada_alumno = tk.Entry(ventana, width=25)
entrada_alumno.grid(row=0, column=1, padx=5)

tk.Label(ventana, text="Materia:").grid(row=1, column=0, padx=10, sticky="w")
entrada_materia = tk.Entry(ventana, width=25)
entrada_materia.grid(row=1, column=1, padx=5)

tk.Label(ventana, text="Calificación:").grid(row=2, column=0, padx=10, sticky="w")
entrada_cal = tk.Entry(ventana, width=10)
entrada_cal.grid(row=2, column=1, padx=5, sticky="w")

cols = ("Alumno", "Materia", "Calificación")
tabla = ttk.Treeview(ventana, columns=cols, show="headings", height=14)
for col in cols:
    tabla.heading(col, text=col)
    tabla.column(col, width=180)
tabla.grid(row=4, column=0, columnspan=4, padx=10, pady=10)

def actualizar_tabla():
    for fila in tabla.get_children():
        tabla.delete(fila)
    for r in datos["registros"]:
        tabla.insert("", tk.END, values=(r["alumno"], r["materia"], r["calificacion"]))

def agregar():
    alumno = entrada_alumno.get().strip()
    materia = entrada_materia.get().strip()
    try:
        cal = float(entrada_cal.get().strip())
        if not (0 <= cal <= 10):
            raise ValueError
    except ValueError:
        messagebox.showwarning("Aviso", "Calificación inválida (0–10).")
        return
    if not alumno or not materia:
        messagebox.showwarning("Aviso", "Completa alumno y materia.")
        return
    for r in datos["registros"]:
        if r["alumno"] == alumno and r["materia"] == materia:
            r["calificacion"] = round(cal, 1)
            guardar(); actualizar_tabla(); return
    datos["registros"].append({"alumno": alumno, "materia": materia, "calificacion": round(cal, 1)})
    guardar()
    actualizar_tabla()

def eliminar():
    sel = tabla.selection()
    if not sel:
        return
    vals = tabla.item(sel[0])["values"]
    datos["registros"] = [r for r in datos["registros"]
                          if not (r["alumno"] == vals[0] and r["materia"] == vals[1])]
    guardar()
    actualizar_tabla()

tk.Button(ventana, text="Agregar / Actualizar", command=agregar).grid(row=3, column=0, padx=10, pady=8, sticky="w")
tk.Button(ventana, text="Eliminar seleccionado", command=eliminar).grid(row=3, column=1, sticky="w")

actualizar_tabla()
ventana.mainloop()
