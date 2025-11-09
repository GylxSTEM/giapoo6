import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog


# Key = ID (placa)
# Value = descripcion

carros = {
    "BKT-458": "Chevrolet Onix (Sedán)",
    "JCW-802": "Renault Duster (SUV)",
    "FHP-921": "Toyota Hilux (Pick-up)",
    "GZV-505": "BYD Seagull (Eléctrico)",
    "DLY-774": "Renault Kangoo (Furgón)",
    "NVC-88G": "MT-09 (Motocicleta)",
    "NVC-88G": "MT-09 (Motocicleta)",
    "NVC-88G": "MT-09 (Motocicleta)",
    "NVC-88G": "MT-09 (Motocicleta)",
    "CQN-183": "Chevrolet Camaro (Deportivo)"
}

#CRUD LOGICA

def crear_elemento():
    
    #CREATE

    placa_elem = entry_id.get()
    desc_elem = entry_desc.get()

    if placa_elem and desc_elem:
        if placa_elem not in carros:
            carros[placa_elem] = desc_elem
            messagebox.showinfo(f"Elemento '{placa_elem}' creado correctamente.")
            limpiar_campos()
            actualizar_lista_elementos()
        else:
            messagebox.showerror("Error", f"El ID '{placa_elem}' ya existe.")
    else:
        messagebox.showwarning("Campos vacíos", "Debe ingresar una placa y una descripción del carro.")

def consultar_elemento():

    #READ

    placa_elem = entry_id.get()
    if placa_elem:
        
        descripcion = carros.get(placa_elem)
        
        if descripcion:
            entry_desc.delete(0, tk.END)
            entry_desc.insert(0, descripcion)
            messagebox.showinfo("Encontrado", f"ID: {placa_elem}\nDesc: {descripcion}")
        else:
            messagebox.showerror("No encontrado", f"No se encontró el elemento con ID '{placa_elem}'.")
            limpiar_campos()
    else:
        messagebox.showwarning("Campo placa vacío", "Debe ingresar una placa para consultar.")

def actualizar_elemento():
    
    #UPDATE
    
    placa_elem = entry_id.get()
    desc_nueva = entry_desc.get()

    if placa_elem and desc_nueva:
        if placa_elem in carros:
            carros[placa_elem] = desc_nueva
            messagebox.showinfo("Éxito", f"Elemento '{placa_elem}' actualizado.")
            limpiar_campos()
            actualizar_lista_elementos()
        else:
            messagebox.showerror("No encontrado", f"No se puede actualizar un elemento que no existe ('{placa_elem}').")
    else:
        messagebox.showwarning("Campos vacíos", "Debe ingresar una placa y la nueva Descripción.")

def eliminar_elemento():
    
    #DELETE

    placa_elem = entry_id.get()
    if placa_elem:
        if placa_elem in carros:
            # Pedir confirmación antes de borrar
            if messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar el elemento '{placa_elem}'?"):
                del carros[placa_elem]
                messagebox.showinfo("Eliminado", f"Elemento '{placa_elem}' eliminado.")
                limpiar_campos()
                actualizar_lista_elementos()
        else:
            messagebox.showerror("No encontrado", f"No se encontró el elemento con ID '{placa_elem}'.")
    else:
        messagebox.showwarning("Campo ID vacío", "Debe ingresar un ID para eliminar.")

#FUNCIONES 2darias

def limpiar_campos():
    entry_id.delete(0, tk.END)
    entry_desc.delete(0, tk.END)
    entry_id.focus() 

def actualizar_lista_elementos():
    
    listbox_elementos.delete(0, tk.END)
    
    
    if not carros:
        listbox_elementos.insert(tk.END, "(No hay elementos)")
    else:
        for placa_elem, desc in carros.items():
            listbox_elementos.insert(tk.END, f"{placa_elem}: {desc}")

def al_seleccionar_item(event):
    
    try:
        seleccion = listbox_elementos.get(listbox_elementos.curselection())
       
        placa_elem = seleccion.split(":")[0]
        desc_elem = carros.get(placa_elem)
        
        if desc_elem:
            entry_id.delete(0, tk.END)
            entry_id.insert(0, placa_elem)
            entry_desc.delete(0, tk.END)
            entry_desc.insert(0, desc_elem)
    except tk.TclError:
        pass 

# PARTE TKINTER 
app = tk.Tk()
app.title("CRUD EN PYTHON \nMedios de transporte")
app.geometry("1000x800")


frame_controles = tk.Frame(app, pady=10)
frame_controles.pack()


tk.Label(frame_controles, text="ID Elemento:", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_id = tk.Entry(frame_controles, width=30, font=("Arial", 12))
entry_id.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_controles, text="Descripción:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_desc = tk.Entry(frame_controles, width=30, font=("Arial", 12))
entry_desc.grid(row=1, column=1, padx=5, pady=5)


frame_botones = tk.Frame(app)
frame_botones.pack(pady=5)

btn_crear = tk.Button(frame_botones, text="Crear (Create)", width=18, command=crear_elemento)
btn_crear.grid(row=0, column=0, padx=5, pady=5)

btn_consultar = tk.Button(frame_botones, text="Consultar (Read)", width=18, command=consultar_elemento)
btn_consultar.grid(row=0, column=1, padx=5, pady=5)

btn_actualizar = tk.Button(frame_botones, text="Actualizar (Update)", width=18, command=actualizar_elemento)
btn_actualizar.grid(row=0, column=2, padx=10, pady=5)

btn_eliminar = tk.Button(frame_botones, text="Eliminar (Delete)", width=18, command=eliminar_elemento)
btn_eliminar.grid(row=0, column=3, padx=5, pady=5)


tk.Label(app, text="Lista Actual:", font=("Arial", 14, "bold")).pack(pady=(10,0))

frame_lista = tk.Frame(app)
frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

scrollbar = tk.Scrollbar(frame_lista, orient=tk.VERTICAL)
listbox_elementos = tk.Listbox(frame_lista, yscrollcommand=scrollbar.set, font=("Courier", 11))
scrollbar.config(command=listbox_elementos.yview)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox_elementos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


listbox_elementos.bind('<<ListboxSelect>>', al_seleccionar_item)

#MAIN ""
actualizar_lista_elementos()
limpiar_campos()
app.mainloop()