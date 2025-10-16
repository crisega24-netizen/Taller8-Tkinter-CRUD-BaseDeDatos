from modeloBaseDeDatos import hacerConexion

class ProductoModel:
    def __init__(self):
        self.conexion = hacerConexion()

    def agregarProducto(self, nombreProducto, precioProducto, stockProducto, categoriaProducto):
        try:
            cursor = self.conexion.cursor()
            sql = "INSERT INTO producto (nombreProducto, precioProducto, stockProducto, categoriaProducto) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (nombreProducto, precioProducto, stockProducto, categoriaProducto))
            self.conexion.commit()
        except:
            print("Error al agregar producto.")
        else:
            print("Producto agregado correctamente.")
        finally:
            cursor.close()

    def consultarProductos(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM producto")
            datos = cursor.fetchall()
        except:
            print("Error al consultar productos.")
            datos = []
        else:
            print("Consulta realizada correctamente.")
        finally:
            cursor.close()
            return datos

    def actualizarProducto(self, idProducto, nombre, precio, stock, categoria):
        try:
            cursor = self.conexion.cursor()
            sql = "UPDATE producto SET nombreProducto=%s, precioProducto=%s, stockProducto=%s, categoriaProducto=%s WHERE idProducto=%s"
            cursor.execute(sql, (nombre, precio, stock, categoria, idProducto))
            self.conexion.commit()
        except:
            print("Error al actualizar producto.")
        else:
            print("Producto actualizado correctamente.")
        finally:
            cursor.close()

    def eliminarProducto(self, idProducto):
        try:
            cursor = self.conexion.cursor()
            sql = "DELETE FROM producto WHERE idProducto=%s"
            cursor.execute(sql, (idProducto,))
            self.conexion.commit()
        except:
            print("Error al eliminar producto.")
        else:
            print("Producto eliminado correctamente.")
        finally:
            cursor.close()

    def valorPorCategoria(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT categoriaProducto, SUM(precioProducto * stockProducto) FROM producto GROUP BY categoriaProducto")
            return cursor.fetchall()
        except:
            return []
        
    def valorTotalInventario(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT SUM(precioProducto * stockProducto) FROM producto")
            total = cursor.fetchone()[0]
            return total if total else 0
        except:
            print("Error al calcular inventario.")
            return 0
        finally:
            cursor.close()

    def productosStockBajo(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM producto WHERE stockProducto < 5")
            return cursor.fetchall()
        except:
            return []