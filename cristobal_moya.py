def leer_opcion():
    
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def obtener_clave_real(codigo, cartelera_dict):
    
    for k in cartelera_dict:
        if k.upper() == codigo.upper():
            return k
    return None

def cupos_genero(genero, peliculas_dict, cartelera_dict):
   
    total_cupos = 0
    for cod, datos in peliculas_dict.items():
        if datos[1].lower() == genero.lower():
            if cod in cartelera_dict:
                total_cupos += cartelera_dict[cod][1]
                
    print(f"El total de cupos disponibles es: {total_cupos}")


def busqueda_precio(p_min, p_max, peliculas_dict, cartelera_dict):

    if p_min < 0 or p_max < 0 or p_min > p_max:
        return
        
    resultados = []
    for cod, datos_cartelera in cartelera_dict.items():
        precio = datos_cartelera[0]
        cupos = datos_cartelera[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            if cod in peliculas_dict:
                titulo = peliculas_dict[cod][0]
                resultados.append(f"{titulo}--{cod}")
                
    if not resultados:
        print("No hay películas en ese rango de precios.")
    else:
        resultados.sort()  
        print(f"Las películas encontradas son: {resultados}")



def buscar_codigo(codigo, cartelera_dict):
   
    for k in cartelera_dict:
        if k.upper() == codigo.upper():
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, cartelera_dict):
    """
    Actualiza el precio en la cartelera si el código existe.
    """
    if buscar_codigo(codigo, cartelera_dict):
        clave_real = obtener_clave_real(codigo, cartelera_dict)
        if clave_real:
            cartelera_dict[clave_real][0] = nuevo_precio
            return True
    return False

def validar_codigo(codigo, cartelera_dict):
    if not codigo or codigo.isspace():
        return False
    if buscar_codigo(codigo, cartelera_dict):
        return False
    return True

def validar_titulo(titulo):
    return bool(titulo and not titulo.isspace())

def validar_genero(genero):
    return bool(genero and not genero.isspace())

def validar_duracion(duracion):
    try:
        val = int(duracion)
        return val > 0
    except ValueError:
        return False

def validar_clasificacion(clasificacion):
    return clasificacion in ['A', 'B', 'C']

def validar_idioma(idioma):
    return bool(idioma and not idioma.isspace())

def validar_es_3d(es_3d):
    return es_3d in ['s', 'n']

def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False

def validar_cupos(cupos):
    try:
        val = int(cupos)
        return val >= 0
    except ValueError:
        return False


def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas_dict, cartelera_dict):
    """
    Registra la película en ambos diccionarios tras transformar los datos requeridos.
    """
    if buscar_codigo(codigo, cartelera_dict):
        return False
    
        formato_3d = True if es_3d == 's' else False
    
    peliculas_dict[codigo] = [titulo, genero, int(duracion), clasificacion, idioma, formato_3d]
    cartelera_dict[codigo] = [int(precio), int(cupos)]
    return True
def eliminar_pelicula(codigo, peliculas_dict, cartelera_dict):
    """
    Elimina los registros correspondientes de ambos diccionarios.
    """
    if buscar_codigo(codigo, cartelera_dict):
        clave_real = obtener_clave_real(codigo, cartelera_dict)
        if clave_real:
            del peliculas_dict[clave_real]
            del cartelera_dict[clave_real]
            return True
    return False

def main():
    peliculas_data = {
        'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
        'P102': ['Noche Ne Neon', 'acción', 125, 'C', 'Ingles', True],
        'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
        'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
        'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
        'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
    }

    cartelera_data = {
        'P101': [5990, 40],
        'P102': [7990, 0],
        'P103': [4990, 25],
        'P104': [6990, 12],
        'P105': [8990, 8],
        'P106': [7490, 3]
    }
    
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()
        
        if opcion == 1:
            genero = input("Ingrese género a consultar: ")
            cupos_genero(genero, peliculas_data, cartelera_data)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, peliculas_data, cartelera_data)
            
        elif opcion == 3:
            while True:
                codigo = input("Ingrese código de película: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        if actualizar_precio(codigo, nuevo_precio, cartelera_data):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser un número entero positivo.")
                except ValueError:
                    print("Debe ingresar un valor entero")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if resp == 'n':
                    break
                    
        elif opcion == 4:
            codigo = input("Ingrese código de película: ")
            titulo = input("Ingrese título: ")
            genero = input("Ingrese género: ")
            duracion = input("Ingrese duración (minutos): ")
            clasificacion = input("Ingrese clasificación: ")
            idioma = input("Ingrese idioma: ")
            es_3d = input("¿Es 3D? (s/n): ").lower()
            precio = input("Ingrese precio: ")
            cupos = input("Ingrese cupos: ")
            
            # Evaluación secuencial e impresión de errores en el programa principal
            if not validar_codigo(codigo, cartelera_data):
                print("Error: Código inválido o ya existente.")
            elif not validar_titulo(titulo):
                print("Error: El título no debe estar vacío.")
            elif not validar_genero(genero):
                print("Error: El género no debe estar vacío.")
            elif not validar_duracion(duracion):
                print("Error: La duración debe ser un número entero mayor que cero.")
            elif not validar_clasificacion(clasificacion):
                print("Error: La clasificación debe ser exactamente 'A', 'B' o 'C'.")
            elif not validar_idioma(idioma):
                print("Error: El idioma no debe estar vacío.")
            elif not validar_es_3d(es_3d):
                print("Error: Debe responder 's' o 'n' para indicar si es 3D.")
            elif not validar_precio(precio):
                print("Error: El precio debe ser un número entero mayor que cero.")
            elif not validar_cupos(cupos):
                print("Error: Los cupos deben ser un número entero mayor o igual a cero.")
            else:
                if agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas_data, cartelera_data):
                    print("Película agregada")
                else:
                    print("El código ya existe")
                    
        elif opcion == 5:
            codigo = input("Ingrese código de película: ")
            if eliminar_pelicula(codigo, peliculas_data, cartelera_data):
                print("Película eliminada")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()