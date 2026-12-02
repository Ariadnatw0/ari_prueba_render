from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

#Conectar con la base de datos
def conectar ():
    return sqlite3.connect("mascotas.db")

#Crear la base de datos y registrar mascotas
def crear_base_datos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mascotas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            especie TEXT,
            edad INTERGER
        )
    """)

    cursor.execute("SELECT COUNT (*) FROM mascotas")
    cantidad = cursor.fetchone ()[0]

    if cantidad == 0:
        mascotas = [
            ("Tugarin", "Perro", 4),
            ("Alyosha", "Perro", 6),
            ("Mitya", "Huron", 6),
            ("Valery", "Perro", 7),
            ("Vody", "Pez", 2),
            ("Odette", "cisne", 3),
            ("Aether", "Conejo", 5),
            ("Xiao", "cuervo", 7),
            ("kazuha", "cuyo", 4),
            ("Scara", "gato", 5)
        ]

        cursor.executemany("""
            INSERT INTO mascotas (nombre, especie, edad)
            VALUES (?, ?, ?) 
        """, mascotas)

    conexion.commit()
    conexion.close()


#Pagina princial y busquedas
@app.route("/", methods = ["GET"])
def inicio ():

    conexion = conectar()
    cursor = conexion.cursor()

    busqueda = request.args.get("busqueda", "todas")
    mascotas = []

    if busqueda == "perros":
        cursor.execute(
            "SELECT * FROM mascotas WHERE especie = ?",
            ("Perro",)
        )

    elif busqueda == "letra":
        cursor.execute(
            "SELECT * FROM mascotas WHERE nombre LIKE ?",
            ("V%",)
        )

    elif busqueda == "edad":
        cursor.execute(
            "SELECT * FROM mascotas WHERE edad > ?",
            (5,)
        )

    else:
        cursor.execute("SELECT * FROM mascotas")

    mascotas = cursor.fetchall()

    conexion.close()
    
    return render_template(
            "index.html",
            mascotas=mascotas,
            busqueda=busqueda
        )

crear_base_datos()

if __name__ == "__main__":
    app.run (debug=True)