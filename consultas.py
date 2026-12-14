import sqlite3

conexion = sqlite3.connect("db.sqlite3")

print("Recados ordenados por likes:")
for fila in conexion.execute(
    "SELECT autor, texto, likes FROM recados_recado ORDER BY likes DESC"
):
    print(fila)

print("Recados por autor:")
for fila in conexion.execute(
    "SELECT autor, COUNT(*) FROM recados_recado GROUP BY autor"
):
    print(fila)