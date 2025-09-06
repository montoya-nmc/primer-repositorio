import tkinter as tk
from tkinter import messagebox as m
from PIL import ImageTk, Image
import json
import os

archivo_usuarios = "usuarios.json"

if os.path.exists(archivo_usuarios):
    with open(archivo_usuarios, "r") as f:
        usuarios = json.load(f)
else:
    usuarios = {}

usuario_logueado = ""

def ocultar_todo():
    for widget in main_frame.winfo_children():
        widget.pack_forget()
    perfil_frame.pack_forget()
    contacto_frame.pack_forget()

def mostrar_inicio():
    ocultar_todo()
    left_login_frame.pack(side="left", fill="y", padx=30, pady=50)
    logo_label.pack(pady=10)
    nombre_empresa_label.pack(pady=10)
    right_frame.pack(side="left", expand=True)

def mostrar_contacto():
    ocultar_todo()
    contacto_frame.pack(pady=30)

def mostrar_perfil():
    ocultar_todo()
    perfil_label.config(text=f"Perfil de {usuario_logueado}")
    perfil_frame.pack(pady=20)

def registrar_usuario():
    usuario = entry_usuario.get()
    contraseña = entry_contraseña.get()

    if not usuario or not contraseña:
        m.showerror("Error", "Rellena todos los campos.")
        return

    if usuario in usuarios:
        m.showerror("Error", "El usuario ya existe.")
    else:
        usuarios[usuario] = contraseña
        with open(archivo_usuarios, "w") as f:
            json.dump(usuarios, f)
        m.showinfo("Éxito", f"Usuario '{usuario}' registrado correctamente.")

def info():
    global usuario_logueado
    usuario = entry_usuario.get()
    contraseña = entry_contraseña.get()

    if not usuario or not contraseña:
        m.showerror("Advertencia", "¡Ingresa los datos correctamente!")
        return

    if usuario in usuarios and usuarios[usuario] == contraseña:
        usuario_logueado = usuario
        m.showinfo("Bienvenido", f"Hola, {usuario} 👋")
        mostrar_perfil()
    else:
        m.showerror("Error", "Usuario o contraseña incorrectos.")

# --- VENTANA PRINCIPAL ---
root = tk.Tk()
root.title("Bienes Raíces")
root.state("zoomed")
root.configure(bg="#ADD8E6")

menu = tk.Menu(root)
root.config(menu=menu)

menu_archivo = tk.Menu(menu, tearoff=0, bg="#90D5FF")
menu_editar = tk.Menu(menu, tearoff=0, bg="#90D5FF")
menu_ayuda = tk.Menu(menu, tearoff=0, bg="#90D5FF")

menu.add_cascade(label="Menú", menu=menu_archivo)
menu.add_cascade(label="Configuración", menu=menu_editar)
menu.add_cascade(label="Ayuda", menu=menu_ayuda)

menu_archivo.add_command(label="Inicio", command=mostrar_inicio)
menu_archivo.add_separator()
menu_archivo.add_command(label="Salir", command=root.quit)

menu_editar.add_command(label="Perfil", command=mostrar_perfil)

menu_ayuda.add_command(label="Contactos", command=mostrar_contacto)
menu_ayuda.add_command(label="Sugerencias")

# --- CONTENEDOR PRINCIPAL ---
main_frame = tk.Frame(root, bg="#ADD8E6")
main_frame.pack(fill="both", expand=True)

# --- LOGIN A LA IZQUIERDA ---
left_login_frame = tk.Frame(main_frame, bg="#ADD8E6")

tk.Label(left_login_frame, text="Iniciar Sesión", font=("Arial", 16, "bold"), bg="#ADD8E6").pack(pady=10)
tk.Label(left_login_frame, text="Usuario:", bg="#ADD8E6").pack()
entry_usuario = tk.Entry(left_login_frame)
entry_usuario.pack()

tk.Label(left_login_frame, text="Contraseña:", bg="#ADD8E6").pack()
entry_contraseña = tk.Entry(left_login_frame, show="*")
entry_contraseña.pack()

tk.Button(left_login_frame, text="Entrar", command=info).pack(pady=10)
tk.Button(left_login_frame, text="Registrarse", command=registrar_usuario).pack(pady=5)

# --- LADO DERECHO (LOGO + EMPRESA) ---
right_frame = tk.Frame(main_frame, bg="#ADD8E6")

imagen_logo = Image.open("foto.jpeg")
imagen_logo = imagen_logo.resize((200, 200))
logo_img = ImageTk.PhotoImage(imagen_logo)
logo_label = tk.Label(right_frame, image=logo_img, bg="#ADD8E6")

nombre_empresa_label = tk.Label(
    right_frame,
    text="Miguel & Nico Bienes Raíces 🏠",
    font=("Helvetica", 18, "bold"),
    bg="#ADD8E6"
)

# --- CONTACTO ---
contacto_frame = tk.Frame(root, bg="#ADD8E6")
tk.Label(contacto_frame, text="Contáctanos 📬", font=("Arial", 16, "bold"), bg="#ADD8E6").pack(pady=10)

correos = [
    "nicolas.montoya@tecnicopascualbreavo.edu.com",
    "miguel.baena@tecnicopascualbreavo.edu.com"
]
telefonos = ["+57 305 445 0072", "+57 302 841 9615"]

for correo in correos:
    tk.Label(contacto_frame, text=correo, font=("Arial", 12), bg="#ADD8E6").pack()

for tel in telefonos:
    tk.Label(contacto_frame, text=tel, font=("Arial", 14), bg="#ADD8E6").pack()

# --- PERFIL ---
perfil_frame = tk.Frame(root, bg="#ADD8E6")
perfil_label = tk.Label(perfil_frame, text="", font=("Arial", 16), bg="#ADD8E6")
perfil_label.pack(pady=20)
tk.Button(perfil_frame, text="Cerrar", command=mostrar_inicio).pack(pady=10)

mostrar_inicio()
root.mainloop()
