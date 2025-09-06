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

# --------------------- FUNCIONES ---------------------
def ocultar_todo():
    for widget in contenido_frame.winfo_children():
        widget.place_forget()
        widget.pack_forget()

def mostrar_inicio():
    ocultar_todo()
    fondo_label.place(x=0, y=0, relwidth=1, relheight=1)
    fondo_label.lower()
    if not usuario_logueado:
        login_frame.place(relx=0.5, y=400, anchor="n")

def mostrar_login():
    ocultar_todo()
    login_frame.place(relx=0.5, rely=0.5, anchor="center")

def mostrar_contacto():
    ocultar_todo()
    contacto_frame.pack(pady=30)

def mostrar_perfil():
    ocultar_todo()
    perfil_label.config(text=f"👤 Perfil de {usuario_logueado}")
    entry_nombre_actual.delete(0, tk.END)
    entry_nombre_actual.insert(0, usuarios[usuario_logueado]["nombre"])
    perfil_frame.pack(pady=20)

def mostrar_sugerencias():
    if not usuario_logueado:
        m.showwarning("Acceso denegado", "Debes iniciar sesión para dejar una sugerencia.")
        mostrar_login()
        return
    ocultar_todo()
    sugerencias_frame.pack(pady=30)

def registrar_usuario():
    usuario = entry_usuario.get()
    contrasena = entry_contrasena.get()
    if not usuario or not contrasena:
        m.showerror("Error", "Rellena todos los campos.")
        return
    if usuario in usuarios:
        m.showerror("Error", "El usuario ya existe.")
    else:
        usuarios[usuario] = {
            "contrasena": contrasena,
            "nombre": usuario
        }
        with open(archivo_usuarios, "w") as f:
            json.dump(usuarios, f)
        m.showinfo("Éxito", f"Usuario '{usuario}' registrado correctamente.")

def info():
    global usuario_logueado
    usuario = entry_usuario.get()
    contrasena = entry_contrasena.get()
    if not usuario or not contrasena:
        m.showerror("Advertencia", "¡Ingresa los datos correctamente!")
        return
    if usuario in usuarios and usuarios[usuario]["contrasena"] == contrasena:
        usuario_logueado = usuario
        m.showinfo("Bienvenido", f"Hola, {usuarios[usuario]['nombre']} 👋")
        mostrar_perfil()
    else:
        m.showerror("Error", "Usuario o contraseña incorrectos.")

def cerrar_sesion():
    global usuario_logueado
    usuario_logueado = ""
    m.showinfo("Sesión cerrada", "Has cerrado sesión.")
    mostrar_inicio()

def cambiar_contrasena():
    nueva = entry_nueva_contrasena.get()
    if nueva:
        usuarios[usuario_logueado]["contrasena"] = nueva
        with open(archivo_usuarios, "w") as f:
            json.dump(usuarios, f)
        m.showinfo("Éxito", "Contraseña actualizada.")
        entry_nueva_contrasena.delete(0, tk.END)
    else:
        m.showwarning("Campo vacío", "Debes escribir una nueva contraseña.")

def cambiar_nombre():
    nuevo_nombre = entry_nombre_actual.get().strip()
    if nuevo_nombre:
        usuarios[usuario_logueado]["nombre"] = nuevo_nombre
        with open(archivo_usuarios, "w") as f:
            json.dump(usuarios, f)
        m.showinfo("Nombre actualizado", f"Nuevo nombre: {nuevo_nombre}")
    else:
        m.showwarning("Campo vacío", "Debes escribir un nombre válido.")

def ver_mis_sugerencias():
    if not usuario_logueado:
        m.showwarning("Sin sesión", "Inicia sesión para ver tus sugerencias.")
        return
    sugerencias_usuario = ""
    if os.path.exists("sugerencias.txt"):
        with open("sugerencias.txt", "r", encoding="utf-8") as f:
            for linea in f:
                if linea.startswith(usuario_logueado + ":"):
                    sugerencias_usuario += linea
    if sugerencias_usuario:
        m.showinfo("Tus sugerencias", sugerencias_usuario)
    else:
        m.showinfo("Sin resultados", "Aún no has enviado sugerencias.")

# --------------------- MENÚ LATERAL CASCADA ---------------------
def crear_boton_cascada(parent, texto, subopciones, ancho=20, alto=2):
    """Crea un botón principal con subbotones desplegables."""
    contenedor = tk.Frame(parent, bg="#4D6A4D")
    contenedor.pack(fill="x")

    # Estado de despliegue
    desplegado = tk.BooleanVar(value=False)

    def toggle():
        if desplegado.get():
            for sub in sub_widgets:
                sub.pack_forget()
            desplegado.set(False)
        else:
            for sub in sub_widgets:
                sub.pack(fill="x", padx=30)
            desplegado.set(True)

    # Botón principal
    btn_principal = tk.Button(
        contenedor, text=texto, command=toggle,
        font=("Arial", 12, "bold"), bg="#4D6A4D", fg="white",
        activebackground="#6A8F6A", activeforeground="white",
        relief="flat", anchor="w", padx=20, pady=10,
        width=ancho, height=alto
    )
    btn_principal.pack(fill="x")

    # Subbotones
    sub_widgets = []
    for sub_texto, comando in subopciones:
        btn_sub = tk.Button(
            contenedor, text=f"• {sub_texto}", command=comando,
            font=("Arial", 11), bg="#6A8F6A", fg="white",
            activebackground="#87A987", activeforeground="white",
            relief="flat", anchor="w", padx=20, pady=5
        )
        sub_widgets.append(btn_sub)

    return contenedor

# --------------------- VENTANA ---------------------
root = tk.Tk()
root.title("Bienes Raíces - RaiZal")
root.geometry("1400x800")
root.configure(bg="#E8E4C6")

main_frame = tk.Frame(root, bg="#FFFFFF")
main_frame.pack(fill="both", expand=True)

menu_lateral = tk.Frame(main_frame, bg="#4D6A4D", width=200)
menu_lateral.pack(side="left", fill="y")

contenido_frame = tk.Frame(main_frame, bg="#FFFFFF")
contenido_frame.pack(side="right", fill="both", expand=True)

boton_estilo = {
    "font": ("Arial", 12, "bold"),
    "bg": "#4D6A4D",
    "fg": "white",
    "activebackground": "#6A8F6A",
    "activeforeground": "white",
    "relief": "flat",
    "bd": 0,
    "anchor": "w",
    "padx": 20,
    "pady": 10,
}

# --------------------- CREAR MENÚ ---------------------
tk.Button(menu_lateral, text="🏠 Inicio", command=mostrar_inicio, **boton_estilo).pack(fill="x")
tk.Button(menu_lateral, text="📬 Contacto", command=mostrar_contacto, **boton_estilo).pack(fill="x")
tk.Button(menu_lateral, text="💡 Sugerencias", command=mostrar_sugerencias, **boton_estilo).pack(fill="x")

crear_boton_cascada(
    menu_lateral,
    "👤 Perfil",
    [
        ("Ver perfil", mostrar_perfil),
        ("Cambiar contraseña", cambiar_contrasena),
        ("Cambiar nombre", cambiar_nombre),
        ("Ver mis sugerencias", ver_mis_sugerencias),
        ("Cerrar sesión", cerrar_sesion),
    ],
    ancho=20,
    alto=1
)

tk.Button(menu_lateral, text="🚪 Salir", command=root.quit, **boton_estilo).pack(fill="x")

# --------------------- IMÁGENES ---------------------
imagen_fondo = Image.open("logo de prueba.PNG").resize((1550, 950))
fondo_img = ImageTk.PhotoImage(imagen_fondo)
fondo_label = tk.Label(contenido_frame, image=fondo_img, bg="#bfe9e2")

# --------------------- LOGIN ---------------------
login_frame = tk.Frame(contenido_frame, bg="#7e9177")

tk.Label(login_frame, text="Iniciar Sesión", font=("Arial", 18, "bold"), bg="#7e9177").pack(pady=(0, 10))
tk.Label(login_frame, text="Usuario:", font=("Arial", 14), bg="#7e9177").pack(anchor="w", padx=5)
entry_usuario = tk.Entry(login_frame, font=("Arial", 14), width=25)
entry_usuario.pack(padx=5, pady=5)

tk.Label(login_frame, text="Contraseña:", font=("Arial", 14), bg="#7e9177").pack(anchor="w", padx=5)
entry_contrasena = tk.Entry(login_frame, show="*", font=("Arial", 14), width=25)
entry_contrasena.pack(padx=5, pady=5)

tk.Button(login_frame, text="Entrar", font=("Arial", 12, "bold"), bg="#7e9177", fg="white", width=20, command=info).pack(pady=10)
tk.Button(login_frame, text="Registrarse", font=("Arial", 12, "bold"), bg="#7e9177", fg="white", width=20, command=registrar_usuario).pack(pady=5)

# --------------------- CONTACTO ---------------------
contacto_frame = tk.Frame(contenido_frame, bg="#ADD8E6")
tk.Label(contacto_frame, text="Contáctanos 📬", font=("Arial", 16, "bold"), bg="#ADD8E6").pack(pady=10)

correos = ["nicolas.montoya@tecnicopascualbreavo.edu.com", "miguel.baena@tecnicopascualbreavo.edu.com"]
telefonos = ["+57 305 445 0072", "+57 302 841 9615"]

for correo in correos:
    tk.Label(contacto_frame, text=correo, font=("Arial", 12), bg="#ADD8E6").pack()

for tel in telefonos:
    tk.Label(contacto_frame, text=tel, font=("Arial", 14), bg="#ADD8E6").pack()

# --------------------- PERFIL ---------------------
perfil_frame = tk.Frame(contenido_frame, bg="#7e9177")
perfil_label = tk.Label(perfil_frame, text="", font=("Arial", 16), bg="#ADD8E6")
perfil_label.pack(pady=10)

tk.Label(perfil_frame, text="Nombre actual:", bg="#7e9177", font=("Arial", 12)).pack()
entry_nombre_actual = tk.Entry(perfil_frame, font=("Arial", 12))
entry_nombre_actual.pack(pady=5)
tk.Button(perfil_frame, text="Actualizar nombre", command=cambiar_nombre).pack(pady=5)

tk.Label(perfil_frame, text="Nueva contraseña:", bg="#7e9177", font=("Arial", 12)).pack()
entry_nueva_contrasena = tk.Entry(perfil_frame, show="*", font=("Arial", 12))
entry_nueva_contrasena.pack(pady=5)
tk.Button(perfil_frame, text="Cambiar contraseña", command=cambiar_contrasena).pack(pady=5)

tk.Button(perfil_frame, text="Ver mis sugerencias", command=ver_mis_sugerencias).pack(pady=5)
tk.Button(perfil_frame, text="Cerrar sesión", bg="#A43E3E", fg="white", command=cerrar_sesion).pack(pady=10)
tk.Button(perfil_frame, text="Volver al inicio", command=mostrar_inicio).pack(pady=5)

# --------------------- SUGERENCIAS ---------------------
sugerencias_frame = tk.Frame(contenido_frame, bg="#E8E4C6")

tk.Label(sugerencias_frame, text="Tus sugerencias nos importan 💌", font=("Arial", 16, "bold"), bg="#79e689").pack(pady=10)
text_sugerencias = tk.Text(sugerencias_frame, width=80, height=15, font=("Arial", 12))
text_sugerencias.pack(pady=10)

def enviar_sugerencias():
    contenido = text_sugerencias.get("1.0", "end").strip()
    if contenido:
        m.showinfo("¡Gracias!", "Tu sugerencia ha sido enviada.")
        text_sugerencias.delete("1.0", "end")
        with open("sugerencias.txt", "a", encoding="utf-8") as f:
            f.write(f"{usuario_logueado if usuario_logueado else 'Anónimo'}: {contenido}\n\n")
    else:
        m.showwarning("Campo vacío", "Por favor escribe una sugerencia antes de enviar.")

tk.Button(sugerencias_frame, text="Enviar sugerencia", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=enviar_sugerencias).pack(pady=10)
tk.Button(sugerencias_frame, text="Volver al inicio", font=("Arial", 10), background="#61994B", command=mostrar_inicio).pack()

# --------------------- INICIO ---------------------
mostrar_inicio()
root.mainloop()
