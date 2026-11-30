from flask import Flask, render_template, request

app = Flask(__name__)

# Datos base del sistema
PRECIO_TARRO = 9000
USUARIOS_REGISTRADOS = {
    "juan": {"contrasena": "admin", "rol": "Administrador"},
    "pepe": {"contrasena": "user", "rol": "Usuario"},
}


def calcular_compra(edad: int, cantidad: int) -> tuple[int, float, float]:
    """Calcula el total sin descuento, el monto descontado y el total final."""
    total_sin_descuento = cantidad * PRECIO_TARRO

    if edad < 18:
        porcentaje_descuento = 0.0
    elif 18 <= edad <= 30:
        porcentaje_descuento = 0.15
    else:
        porcentaje_descuento = 0.25

    descuento = int(total_sin_descuento * porcentaje_descuento)
    total_pagar = total_sin_descuento - descuento
    return total_sin_descuento, descuento, total_pagar


def validar_usuario(nombre: str, contrasena: str) -> str:
    """Verifica credenciales y retorna el mensaje correspondiente."""
    datos_usuario = USUARIOS_REGISTRADOS.get(nombre)
    if datos_usuario and datos_usuario["contrasena"] == contrasena:
        return f"Bienvenido {datos_usuario['rol']} {nombre}"
    return "Usuario o contraseña incorrectos"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad", 0))
        cantidad = int(request.form.get("cantidad", 0))

        total_sin_descuento, descuento, total_pagar = calcular_compra(edad, cantidad)

        resultado = {
            "nombre": nombre,
            "edad": edad,
            "cantidad": cantidad,
            "total_sin_descuento": total_sin_descuento,
            "descuento": descuento,
            "total_pagar": total_pagar,
        }

    return render_template("ejercicio1.html", resultado=resultado)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    usuario_ingresado = ""

    if request.method == "POST":
        usuario_ingresado = request.form.get("usuario", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje = validar_usuario(usuario_ingresado, contrasena)

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje,
        usuario=usuario_ingresado,
    )


if __name__ == "__main__":
    app.run(debug=True)