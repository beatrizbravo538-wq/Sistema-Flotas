import pyodbc

class Seguimiento_GPS:
    def __init__(self, id_seguimiento, id_vehiculo, latitud, longitud, fecha_hora):
        self.id_seguimiento = id_seguimiento
        self.id_vehiculo = id_vehiculo
        self.latitud = latitud
        self.longitud = longitud
        self.fecha_hora = fecha_hora

    @staticmethod
    def conectar_bd():
        try:
            connection = pyodbc.connect('DRIVER={SQL Server};SERVER=localhost;DATABASE=Autos;UID=sa;PWD=123456789')
            return connection
        except Exception as ex:
            print("Error al conectar a la base de datos:", ex)
            return None

    def insertar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    INSERT INTO SeguimientosGPS (id_seguimiento, id_vehiculo, latitud, longitud, fecha_hora)
                    VALUES (?, ?, ?, ?, ?)
                ''', (self.id_seguimiento, self.id_vehiculo, self.latitud, self.longitud, self.fecha_hora))
                connection.commit()
                print("Seguimiento GPS insertado correctamente.")
            except Exception as ex:
                print("Error al insertar seguimiento GPS:", ex)
            finally:
                connection.close()

    @staticmethod
    def obtener_por_id(id_seguimiento):
        connection = Seguimiento_GPS.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT * FROM SeguimientosGPS WHERE id_seguimiento = ?', (id_seguimiento,))
                seguimiento = cursor.fetchone()
                if seguimiento:
                    return Seguimiento_GPS(*seguimiento)
                else:
                    print("Seguimiento GPS no encontrado.")
                    return None
            except Exception as ex:
                print("Error al obtener seguimiento GPS:", ex)
            finally:
                connection.close()

    def actualizar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    UPDATE SeguimientosGPS
                    SET id_vehiculo = ?, latitud = ?, longitud = ?, fecha_hora = ?
                    WHERE id_seguimiento = ?
                ''', (self.id_vehiculo, self.latitud, self.longitud, self.fecha_hora, self.id_seguimiento))
                connection.commit()
                print("Seguimiento GPS actualizado correctamente.")
            except Exception as ex:
                print("Error al actualizar seguimiento GPS:", ex)
            finally:
                connection.close()

    @staticmethod
    def eliminar(id_seguimiento):
        connection = Seguimiento_GPS.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('DELETE FROM SeguimientosGPS WHERE id_seguimiento = ?', (id_seguimiento,))
                connection.commit()
                print("Seguimiento GPS eliminado correctamente.")
            except Exception as ex:
                print("Error al eliminar seguimiento GPS:", ex)
            finally:
                connection.close()