from modeloBaseDeDatos import hacerConexion

class ClienteModel:
    def __init__(self):
        self.conexion = hacerConexion()

    def agregarCliente(self, nombre, apellido, email, historial):
        try:
            cursor = self.conexion.cursor()
            sql = "INSERT INTO cliente (nombreCliente, apellidoCliente, emailCliente, historialCliente) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (nombre, apellido, email, historial))
            self.conexion.commit()
        except:
            print("Error al agregar cliente.")
        else:
            print("Cliente agregado correctamente.")
        finally:
            cursor.close()

    def consultarClientes(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM cliente")
            datos = cursor.fetchall()
        except:
            print("Error al consultar clientes.")
            datos = []
        else:
            print("Consulta de clientes exitosa.")
        finally:
            cursor.close()
            return datos

    def actualizarCliente(self, idCliente, nombre, apellido, email, historial):
        try:
            cursor = self.conexion.cursor()
            sql = "UPDATE cliente SET nombreCliente=%s, apellidoCliente=%s, emailCliente=%s, historialCliente=%s WHERE idCliente=%s"
            cursor.execute(sql, (nombre, apellido, email, historial, idCliente))
            self.conexion.commit()
        except:
            print("Error al actualizar cliente:")
        else:
            print("Cliente actualizado correctamente.")
        finally:
            cursor.close()

    def eliminarCliente(self, idCliente):
        try:
            cursor = self.conexion.cursor()
            sql = "DELETE FROM cliente WHERE idCliente=%s"
            cursor.execute(sql, (idCliente,))
            self.conexion.commit()
        except:
            print("Error al eliminar cliente.")
        else:
            print("Cliente eliminado correctamente.")
        finally:
            cursor.close()

    def totalComprasPorCliente(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT nombreCliente, SUM(historialCliente) FROM cliente GROUP BY nombreCliente")
            return cursor.fetchall()
        except:
            return []

    def valorTotalCompras(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT SUM(historialCliente) FROM cliente")
            total = cursor.fetchone()[0]
            return total if total else 0
        except:
            return 0