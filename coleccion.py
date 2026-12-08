import pickle

ARCHIVO_TEXTO = "canciones.txt"
ARCHIVO_BINARIO = "estadisticas.bin"

def crear_archivos():
    try:
        with open(ARCHIVO_TEXTO, "a", encoding="utf-8"):
            pass

        with open(ARCHIVO_BINARIO, "ab"):
            pass

    except OSError as error:
        print("Error al crear los archivos:", error)

def guardar_binario(nombre, reproducciones, calificacion):
    datos = {
        "nombre": nombre,
        "reproducciones": reproducciones,
        "calificacion": calificacion
    }

    with open(ARCHIVO_BINARIO, "ab") as archivo:
        pickle.dump(datos, archivo)

def agregar_cancion():
    try:
        print("\n--- AGREGAR CANCION ---")

        nombre = input("Nombre de la cancion: ").strip()
        artista = input("Artista: ").strip()
        genero = input("Genero musical: ").strip()
        anio = int(input("Año de lanzamiento: "))
        reproducciones = int(input("Numero de reproducciones: "))
        calificacion = float(input("Calificacion del 1 al 10: "))

        if not nombre or not artista or not genero:
            raise ValueError("Los campos no pueden estar vacios.")

        if any("|" in dato for dato in (nombre, artista, genero)):
            raise ValueError("No se permite utilizar el simbolo |.")

        if anio <= 0:
            raise ValueError("El año debe ser positivo.")

        if reproducciones < 0:
            raise ValueError("Las reproducciones no pueden ser negativas.")

        if not 1 <= calificacion <= 10:
            raise ValueError("La calificacion debe estar entre 1 y 10.")

        with open(ARCHIVO_TEXTO, "a", encoding="utf-8") as archivo:
            archivo.write(
                f"{nombre}|{artista}|{genero}|{anio}\n"
            )

        guardar_binario(nombre, reproducciones, calificacion)

        print("Cancion agregada correctamente.")

    except ValueError as error:
        print("Error en los datos:", error)

    except OSError as error:
        print("Error al guardar los archivos:", error)

    finally:
        print("Proceso de registro finalizado.")

def mostrar_cancion(linea):
    nombre, artista, genero, anio = linea.strip().split("|")

    print("\nNombre:", nombre)
    print("Artista:", artista)
    print("Genero:", genero)
    print("Año:", anio)
    print("-" * 35)

def mostrar_coleccion():
    try:
        print("\n--- COLECCION MUSICAL ---")

        with open(ARCHIVO_TEXTO, "r", encoding="utf-8") as archivo:
            canciones = archivo.readlines()

        if not canciones:
            print("La coleccion esta vacia.")
        else:
            for cancion in canciones:
                mostrar_cancion(cancion)

    except FileNotFoundError:
        print("No se encontro el archivo de canciones.")

    except (OSError, ValueError) as error:
        print("Error al leer el archivo:", error)

def buscar_cancion():
    try:
        nombre = input("\nNombre de la cancion a buscar: ").strip()

        if not nombre:
            raise ValueError("Debes ingresar un nombre.")

        encontrado = False

        with open(ARCHIVO_TEXTO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                if datos[0].lower() == nombre.lower():
                    mostrar_cancion(linea)
                    encontrado = True

        if not encontrado:
            print("Cancion no encontrada.")

    except FileNotFoundError:
        print("El archivo de canciones no existe.")

    except ValueError as error:
        print("Error:", error)

    except OSError as error:
        print("Error al abrir el archivo:", error)

def mostrar_binarios():
    try:
        print("\n--- ESTADISTICAS MUSICALES ---")

        with open(ARCHIVO_BINARIO, "rb") as archivo:
            encontrado = False

            while archivo.read(1):
                archivo.seek(-1, 1)
                datos = pickle.load(archivo)
                encontrado = True

                print("\nCancion:", datos["nombre"])
                print("Reproducciones:", datos["reproducciones"])
                print("Calificacion:", datos["calificacion"])
                print("-" * 35)

            if not encontrado:
                print("No hay estadisticas registradas.")

    except FileNotFoundError:
        print("El archivo binario no existe.")

    except (pickle.UnpicklingError, EOFError):
        print("Error: el archivo binario esta dañado.")

    except OSError as error:
        print("Error al abrir el archivo binario:", error)

    finally:
        print("Lectura de datos finalizada.")

def menu():
    crear_archivos()

    while True:
        print("\n===== MI COLECCION MUSICAL 2.0 =====")
        print("1. Agregar cancion")
        print("2. Mostrar coleccion completa")
        print("3. Buscar cancion por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            agregar_cancion()

        elif opcion == "2":
            mostrar_coleccion()

        elif opcion == "3":
            buscar_cancion()

        elif opcion == "4":
            mostrar_binarios()

        elif opcion == "5":
            print("Gracias por utilizar Mi Coleccion Musical.")
            break

        else:
            print("Opcion incorrecta. Intenta nuevamente.")

if __name__ == "__main__":
    menu()
