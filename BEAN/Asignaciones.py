# Asignaciones Class
import pyodbc

class Asignaciones:
    def __init__(self, id_asignacion, id_vehiculo, id_conductor, id_ruta, fecha_asignacion, tiempo_estimado, distancia):
        self.id_asignacion = None
        self.id_vehiculo = id_vehiculo
        self.id_conductor = id_conductor
        self.id_ruta = id_ruta
        self.fecha_asignacion = fecha_asignacion
        self.tiempo_estimado = tiempo_estimado
        self.distancia = distancia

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
                    INSERT INTO Asignaciones (id_vehiculo, id_conductor, id_ruta, fecha_asignacion, tiempo_estimado, distancia)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (self.id_vehiculo, self.id_conductor, self.id_ruta, self.fecha_asignacion, self.tiempo_estimado, self.distancia))
                connection.commit()
                print("Asignación insertada correctamente.")
            except Exception as ex:
                print("Error al insertar asignación:", ex)
            finally:
                connection.close()

                #insertar desde la interfaz de rutas
    def insertar_interfaz(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    INSERT INTO Asignaciones (id_asignacion, id_vehiculo, id_conductor, id_ruta)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (self.id_asignacion, self.id_vehiculo, self.id_conductor, self.id_ruta))
                connection.commit()
                print("Asignación insertada correctamente.")
            except Exception as ex:
                print("Error al insertar asignación:", ex)
            finally:
                connection.close()

    @staticmethod
    def obtener_por_id(id_asignacion):
        connection = Asignaciones.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT * FROM Asignaciones WHERE id_asignacion = ?', (id_asignacion,))
                asignacion = cursor.fetchone()
                if asignacion:
                    return Asignaciones(*asignacion)
                else:
                    print("Asignación no encontrada.")
                    return None
            except Exception as ex:
                print("Error al obtener asignación:", ex)
            finally:
                connection.close()

    def actualizar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    UPDATE Asignaciones
                    SET id_vehiculo = ?, id_conductor = ?, id_ruta = ?, fecha_asignacion = ?, hora_salida = ?, hora_llegada = ?, tiempo_estimado = ?, distancia = ?
                    WHERE id_asignacion = ?
                ''', (self.id_vehiculo, self.id_conductor, self.id_ruta, self.fecha_asignacion, self.hora_salida, self.hora_llegada, self.tiempo_estimado, self.distancia, self.id_asignacion))
                connection.commit()
                print("Asignación actualizada correctamente.")
            except Exception as ex:
                print("Error al actualizar asignación:", ex)
            finally:
                connection.close()

    @staticmethod
    def eliminar(id_asignacion):
        connection = Asignaciones.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('DELETE FROM Asignaciones WHERE id_asignacion = ?', (id_asignacion,))
                connection.commit()
                print("Asignación eliminada correctamente.")
            except Exception as ex:
                print("Error al eliminar asignación:", ex)
            finally:
                connection.close()

                #agregué
    
    @staticmethod
    def obtener_por_id_vehiculo(id_vehiculo):
        connection = Asignaciones.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    SELECT A.id_asignacion, A.id_vehiculo, A.id_conductor, A.id_ruta, A.fecha_asignacion, A.tiempo_estimado, A.distancia,
                           V.placa, C.nombre, C.dni, C.licencia, R.avenida_inicio, R.distrito_inicio, R.ciudad_inicio, R.region_inicio
                    FROM Asignaciones A
                    JOIN Vehiculos V ON A.id_vehiculo = V.id_vehiculo
                    JOIN Conductores C ON A.id_conductor = C.id_conductor
                    JOIN Rutas R ON A.id_ruta = R.id_ruta
                    WHERE A.id_vehiculo = ?
                ''', (id_vehiculo,))
                asignacion = cursor.fetchone()
                if asignacion:
                    return {
                        'id_asignacion': asignacion[0],
                        'id_vehiculo': asignacion[1],
                        'id_conductor': asignacion[2],
                        'id_ruta': asignacion[3],
                        'fecha_asignacion': asignacion[4],
                        'tiempo_estimado': asignacion[5],
                        'distancia': asignacion[6],
                        'placa': asignacion[7],
                        'nombre_conductor': asignacion[8],
                        'dni_conductor': asignacion[9],
                        'licencia_conductor': asignacion[10],
                        'avenida_inicio': asignacion[11],
                        'distrito_inicio': asignacion[12],
                        'ciudad_inicio': asignacion[13],
                        'region_inicio': asignacion[14]
                    }
                else:
                    return None
            except Exception as ex:
                print("Error al obtener asignación por ID de vehículo:", ex)
            finally:
                connection.close()

        @staticmethod
        def obtener_info_ruta(id_ruta):
            connection = Asignaciones.conectar_bd()
            if connection:
                try:
                    cursor = connection.cursor()
                    cursor.execute('''
                        SELECT avenida_inicio, distrito_inicio, ciudad_inicio, region_inicio, codigo_postal_inicio
                        FROM Rutas
                        WHERE id_ruta = ?
                    ''', (id_ruta,))
                    ruta = cursor.fetchone()
                    if ruta:
                        return {
                            'avenida_inicio': ruta[0],
                            'distrito_inicio': ruta[1],
                            'ciudad_inicio': ruta[2],
                            'region_inicio': ruta[3],
                            'codigo_postal_inicio': ruta[4]
                        }
                    else:
                        return None
                except Exception as ex:
                    print("Error al obtener información de ruta:", ex)
                finally:
                    connection.close()






        