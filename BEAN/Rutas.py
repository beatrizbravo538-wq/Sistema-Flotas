import pyodbc

class Rutas:
    def __init__(self, id_ruta, avenida_inicio, distrito_inicio, ciudad_inicio, region_inicio, zip_inicio, pais_inicio,
                 avenida_destino, distrito_destino, ciudad_destino, region_destino, zip_destino, pais_destino):
        self.id_ruta = id_ruta
        self.avenida_inicio = avenida_inicio
        self.distrito_inicio = distrito_inicio,
        self.ciudad_inicio = ciudad_inicio
        self.region_inicio = region_inicio
        self.zip_inicio = zip_inicio
        self.pais_inicio = pais_inicio
        self.avenida_destino = avenida_destino
        self.distrito_destino = distrito_destino
        self.ciudad_destino = ciudad_destino
        self.region_destino = region_destino
        self.zip_destino = zip_destino
        self.pais_destino = pais_destino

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
                # Ensure attributes are not tuples and use only the first element if they are
                avenida_inicio = self.avenida_inicio if not isinstance(self.avenida_inicio, tuple) else self.avenida_inicio[0]
                distrito_inicio = self.distrito_inicio if not isinstance(self.distrito_inicio, tuple) else self.distrito_inicio[0]
                ciudad_inicio = self.ciudad_inicio if not isinstance(self.ciudad_inicio, tuple) else self.ciudad_inicio[0]
                region_inicio = self.region_inicio if not isinstance(self.region_inicio, tuple) else self.region_inicio[0]
                zip_inicio = self.zip_inicio if not isinstance(self.zip_inicio, tuple) else self.zip_inicio[0]
                pais_inicio = self.pais_inicio if not isinstance(self.pais_inicio, tuple) else self.pais_inicio[0]
                
                avenida_destino = self.avenida_destino if not isinstance(self.avenida_destino, tuple) else self.avenida_destino[0]
                distrito_destino = self.distrito_destino if not isinstance(self.distrito_destino, tuple) else self.distrito_destino[0]
                ciudad_destino = self.ciudad_destino if not isinstance(self.ciudad_destino, tuple) else self.ciudad_destino[0]
                region_destino = self.region_destino if not isinstance(self.region_destino, tuple) else self.region_destino[0]
                zip_destino = self.zip_destino if not isinstance(self.zip_destino, tuple) else self.zip_destino[0]
                pais_destino = self.pais_destino if not isinstance(self.pais_destino, tuple) else self.pais_destino[0]

                cursor = connection.cursor()
                cursor.execute('''
                    INSERT INTO Rutas (avenida_inicio, distrito_inicio, ciudad_inicio, region_inicio, zip_inicio, pais_inicio,
                                        avenida_destino, distrito_destino, ciudad_destino, region_destino, zip_destino, pais_destino)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (avenida_inicio, distrito_inicio, ciudad_inicio, region_inicio, zip_inicio, pais_inicio,
                    avenida_destino, distrito_destino, ciudad_destino, region_destino, zip_destino, pais_destino))

                # Commit the transaction
                connection.commit()

                # Get the auto-generated id_ruta
                self.id_ruta = cursor.execute("SELECT SCOPE_IDENTITY()").fetchone()[0]

                print("Ruta insertada correctamente")
            except Exception as ex:
                print("Error al insertar ruta:", ex)
            finally:
                connection.close()

    @staticmethod
    def obtener_por_id(id_ruta):
        connection = Rutas.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT * FROM Rutas WHERE id_ruta = ?', (id_ruta,))
                ruta = cursor.fetchone()
                if ruta:
                    return Rutas(*ruta)
                else:
                    print("Ruta no encontrada.")
                    return None
            except Exception as ex:
                print("Error al obtener ruta:", ex)
            finally:
                connection.close()

    def actualizar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    UPDATE Rutas
                    SET avenida_inicio = ?, distrito_inicio = ?, ciudad_inicio = ?, region_inicio = ?, zip_inicio = ?, pais_inicio = ?,
                        avenida_destino = ?, distrito_destino = ?, ciudad_destino = ?, region_destino = ?, zip_destino = ?, pais_destino = ?
                    WHERE id_ruta = ?
                ''', (self.avenida_inicio, self.distrito_inicio, self.ciudad_inicio, self.region_inicio, self.zip_inicio, self.pais_inicio,
                      self.avenida_destino, self.distrito_destino, self.ciudad_destino, self.region_destino, self.zip_destino, self.pais_destino, self.id_ruta))
                connection.commit()
                print("Ruta actualizada correctamente.")
            except Exception as ex:
                print("Error al actualizar ruta:", ex)
            finally:
                connection.close()

    @staticmethod
    def eliminar(id_ruta):
        connection = Rutas.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('DELETE FROM Rutas WHERE id_ruta = ?', (id_ruta,))
                connection.commit()
                if cursor.rowcount > 0:
                    print(f"Ruta con ID {id_ruta} eliminada correctamente.")
                else:
                    print(f"No se encontró ruta con ID {id_ruta}.")
            except Exception as ex:
                print("Error al eliminar ruta:", ex)
            finally:
                connection.close()
