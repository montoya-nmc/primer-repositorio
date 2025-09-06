import tkinter as tk
from tkinter import messagebox as m
from PIL import ImageTk, Image


def mostrar_login():          
    ocultar_todo()
    login_frame.pack(pady=10)

def mostrar_inicio():
    ocultar_todo()
    logo_label.pack(pady=10)
    nombre_empresa_label.pack(pady=10)

def mostrar_contacto():
    ocultar_todo()
    contacto_frame.pack(pady=30)

def ocultar_todo():
    login_frame.pack_forget()
    contacto_frame.pack_forget()
    nombre_empresa_label.pack_forget()
    logo_label.pack_forget()

def info():
    usuario = entry_usuario.get()
    contraseña = entry_contraseña.get()
    if not usuario or not contraseña:
        m.showerror("Advertencia", "¡Ingresa los datos correctamente!")
    else:
        m.showinfo("Bienvenido", f"Hola, {usuario} 👋")


root = tk.Tk()
root.title("Bienes Raíces")
root.geometry("1000x500")
root.configure(bg="#ADD8E6")


menu = tk.Menu(root)
root.config(menu=menu)

menu_archivo = tk.Menu(menu, tearoff=0, bg="#90D5FF")
menu_editar = tk.Menu(menu, tearoff=0, bg="#90D5FF")
menu_ayuda = tk.Menu(menu, tearoff=0, bg="#90D5FF")


menu.add_cascade(label="Menú", menu=menu_archivo)
menu.add_cascade(label="Configuración", menu=menu_editar)
menu.add_cascade(label="Ayuda", menu=menu_ayuda)
boton_login=tk.Button(root, text="inicio de sesion", command=mostrar_login).pack()
menu_archivo.add_command(label="Inicio", command=mostrar_inicio)

menu_preferencias = tk.Menu(menu_archivo, tearoff=0)
menu_preferencias.add_command(label="Opción 1")
menu_preferencias.add_command(label="Opción 2")
menu_preferencias.add_command(label="Opción 3")
menu_archivo.add_cascade(label="Preferencias", menu=menu_preferencias)

menu_archivo.add_command(label="Iniciar sesión", command=mostrar_login)
menu_archivo.add_separator()
menu_archivo.add_command(label="Salir", command=root.quit)

menu_editar.add_command(label="Idioma")
menu_editar.add_command(label="perfil")
menu_ayuda.add_command(label="Contactos", command=mostrar_contacto)
menu_ayuda.add_command(label="Preguntas frecuentes")


imagen_logo = Image.open("foto.jpeg")  
imagen_logo = imagen_logo.resize((200, 200))  
logo_img = ImageTk.PhotoImage(imagen_logo)
logo_label = tk.Label(root, image=logo_img, bg="#ADD8E6")


nombre_empresa_label = tk.Label(
    root,
    text="Miguel & Nico Bienes Raíces 🏠",
    font=("arial", 18, "bold"),
    bg="#ADD8E6"
)


login_frame = tk.Frame(root, bg="#ADD8E6")

tk.Label(login_frame, text="Iniciar Sesión", font=("Arial", 16, "bold"), bg="#ADD8E6").pack(pady=10)
tk.Label(login_frame, text="Usuario:", bg="#ADD8E6").pack()
entry_usuario = tk.Entry(login_frame)
entry_usuario.pack()

tk.Label(login_frame, text="Contraseña:", bg="#ADD8E6").pack()
entry_contraseña = tk.Entry(login_frame, show="*")
entry_contraseña.pack()

tk.Button(login_frame, text="Entrar", command=info).pack(pady=10)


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


mostrar_inicio()

root.mainloop()
