from flask import Flask, render_template, request, redirect
import json

# Creamos la aplicación Flask
app = Flask(__name__)


# Función para leer los datos del archivo JSON
def cargar_cocineros():

    with open("cocineros.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos


# Función para guardar los cambios en el JSON
def guardar_cocineros(cocineros):

    with open("cocineros.json", "w", encoding="utf-8") as archivo:
        json.dump(cocineros, archivo, indent=4, ensure_ascii=False)


# Página principal (GET)
# Muestra todos los cocineros
@app.route("/")
def mostrar_cocineros():

    cocineros = cargar_cocineros()

    return render_template(
        "index.html",
        cocineros=cocineros
    )


# Página para añadir cocineros
# Permite mostrar el formulario (GET)
# y guardar datos (POST)
@app.route("/nuevo", methods=["GET", "POST"])
def agregar_cocinero():

    if request.method == "POST":

        cocineros = cargar_cocineros()


        nuevo_cocinero = {

            "nombre": request.form["nombre"],
            "especialidad": request.form["especialidad"],
            "experiencia": int(request.form["experiencia"])

        }


        # Añadimos el nuevo cocinero a la lista
        cocineros.append(nuevo_cocinero)


        # Guardamos el JSON actualizado
        guardar_cocineros(cocineros)


        return redirect("/")


    return render_template("nuevo.html")



# Ejecutar servidor
if __name__ == "__main__":
    app.run(debug=True)