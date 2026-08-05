import sqlite3


conexion = sqlite3.connect("materiales.db")

cursor = conexion.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS materiales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    estado TEXT NOT NULL,
    ubicacion TEXT NOT NULL,
    fecha_ingreso TEXT NOT NULL
)
""")

conexion.commit()
conexion.close()

print("Base de datos creada correctamente.")

def agregar_material(nombre, cantidad, estado, ubicacion, fecha):
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()

    cursor.execute("""
    INSERT INTO materiales(nombre, cantidad, estado, ubicacion, fecha_ingreso)
    VALUES(?, ?, ?, ?, ?)
    """,(nombre,cantidad,estado,ubicacion,fecha))

    conexion.commit()
    conexion.close()

def consultar_materiales():
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM materiales")
    datos = cursor.fetchall()

    conexion.close()


    return datos

def actualizar_material(id, nombre, cantidad, estado, ubicacion, fecha):

    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE materiales
        SET nombre=?, cantidad=?, estado=?, ubicacion=?, fecha_ingreso=?
        WHERE id=?
    """,(nombre, cantidad, estado, ubicacion, fecha, id))

    conexion.commit()
    conexion.close()

def eliminar_material(id):

    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM materiales WHERE id=?",
        (id,)
    )

    conexion.commit()
    conexion.close()



