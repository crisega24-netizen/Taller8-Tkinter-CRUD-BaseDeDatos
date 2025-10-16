import mysql.connector
def hacerConexion():
    conexion = mysql.connector.connect(host = "localhost", database = "escuela", user = "root", password = "")
    if conexion.is_connected():
        print("Conexión exitosa.....")
    else:
        print("Error de conexión......")
    return conexion

