import pyodbc
import os

class Conductores:
    def __init__(self, id_conductor, nombre, dni, licencia, tipo_licencia, telefono, direccion, fecha_registro, foto_conductor=None):
        self.id_conductor = id_conductor
        self.nombre = nombre
        self.dni = dni
        self.licencia = licencia
        self.tipo_licencia = tipo_licencia
        self.telefono = telefono
        self.direccion = direccion
        self.fecha_registro = fecha_registro
        self.foto_conductor = foto_conductor  # Atributo para almacenar la foto del conductor (opcional)

    @staticmethod
    def conectar_bd():
        try:
            connection = pyodbc.connect('DRIVER={SQL Server};SERVER=localhost;DATABASE=Autos;UID=sa;PWD=123456789')
            return connection
        except Exception as ex:
            print("Error al conectar a la base de datos:", ex)
            return None

    @staticmethod
    def generar_id_conductor():
        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT MAX(id_conductor) FROM Conductores')
                max_id = cursor.fetchone()[0]
                if max_id is None:
                    return 1  # Si no hay registros, empezar con 1
                return max_id + 1  # Incrementar el ID máximo encontrado
            except Exception as ex:
                print("Error al generar ID del conductor:", ex)
                return None
            finally:
                connection.close()

    def insertar(self):
        if self.id_conductor is None:
            self.id_conductor = Conductores.generar_id_conductor()  # Generar ID automáticamente

        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                sql = '''
                    INSERT INTO Conductores (id_conductor, nombre, dni, licencia, tipo_licencia, telefono, direccion, fecha_registro)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                '''
                params = (
                    self.id_conductor,
                    self.nombre,
                    self.dni,
                    self.licencia,
                    self.tipo_licencia,
                    self.telefono,
                    self.direccion,
                    self.fecha_registro
                )
                print(f"SQL: {sql}")
                print(f"Params: {params}")
                cursor.execute(sql, params)
                connection.commit()
                print("Conductor insertado correctamente con ID:", self.id_conductor)
            except pyodbc.Error as ex:
                print("Error al insertar conductor:", ex)
            finally:
                connection.close()

    @staticmethod
    def eliminar(id_conductor):
        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                sql = 'DELETE FROM Conductores WHERE id_conductor = ?'
                params = (id_conductor,)
                print(f"SQL: {sql}")
                print(f"Params: {params}")
                cursor.execute(sql, params)
                connection.commit()
                if cursor.rowcount > 0:
                    print(f"Conductor con ID {id_conductor} eliminado correctamente.")
                else:
                    print(f"No se encontró conductor con ID {id_conductor}.")
            except pyodbc.Error as ex:
                print("Error al eliminar conductor:", ex)
            finally:
                connection.close()

    def actualizar(self):
        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                sql = '''
                    UPDATE Conductores
                    SET nombre = ?, dni = ?, licencia = ?, tipo_licencia = ?, telefono = ?, direccion = ?, fecha_registro = ?
                    WHERE id_conductor = ?
                '''
                params = (
                    self.nombre,
                    self.dni,
                    self.licencia,
                    self.tipo_licencia,
                    self.telefono,
                    self.direccion,
                    self.fecha_registro,
                    self.id_conductor
                )
                print(f"SQL: {sql}")
                print(f"Params: {params}")
                cursor.execute(sql, params)
                connection.commit()
                if cursor.rowcount > 0:
                    print(f"Conductor con ID {self.id_conductor} actualizado correctamente.")
                else:
                    print(f"No se encontró conductor con ID {self.id_conductor}.")
            except pyodbc.Error as ex:
                print("Error al actualizar conductor:", ex)
            finally:
                connection.close()

    # Método para cargar una imagen y convertirla en binario (para insertar o actualizar)
    @staticmethod
    def cargar_foto(ruta_foto):
        if ruta_foto and os.path.exists(ruta_foto):
            with open(ruta_foto, 'rb') as file:
                return file.read()  # Leer la imagen como bytes
        return None  # Si no existe la imagen o la ruta es inválida
    
    @staticmethod
    def obtener_por_id(id_conductor):
        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                sql = '''
                    SELECT id_conductor, nombre, dni, licencia, tipo_licencia, telefono, direccion, fecha_registro
                    FROM Conductores
                    WHERE id_conductor = ?
                '''
                params = (id_conductor,)
                cursor.execute(sql, params)
                row = cursor.fetchone()
                if row:
                    return {
                        'id_conductor': row[0],
                        'nombre': row[1],
                        'dni': row[2],
                        'licencia': row[3],
                        'tipo_licencia': row[4],
                        'telefono': row[5],
                        'direccion': row[6],
                        'fecha_registro': row[7]
                    }
                else:
                    print(f"No se encontró el conductor con ID {id_conductor}.")
                    return None
            except pyodbc.Error as ex:
                print("Error al obtener conductor:", ex)
                return None
            finally:
                connection.close()


    @staticmethod
    def get_conductor_id_by_dni(dni):
        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT id_conductor FROM Conductores WHERE dni = ?', (dni,))
                conductor_id = cursor.fetchone()
                if conductor_id:
                    return conductor_id[0]
                else:
                    print(f"No se encontró el conductor con el DNI {dni}.")
                    return None
            except pyodbc.Error as ex:
                print(f"Error al obtener id_conductor por DNI {dni}:", ex)
                return None
            finally:
                connection.close()
