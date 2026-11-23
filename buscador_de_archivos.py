import os


def limpiar_texto(texto):
    # Quita espacios y comillas al inicio y al final del texto
    texto = texto.strip()
    texto = texto.strip('"')
    texto = texto.strip("'")
    texto = texto.strip()
    return texto


def normalizar_extension(extension):
    # Deja la extension en minusculas y con punto al inicio
    extension = limpiar_texto(extension)
    extension = extension.lower()
    if extension != "" and not extension.startswith("."):
        extension = "." + extension
    return extension


def buscar_archivos(carpeta, nombre_buscado, extension):
    # Busca archivos que contengan el nombre buscado y extension pedida (si se indico alguna)
    resultados = []
    total_encontrados = 0
    total_archivos_revisados = 0

    # Recorre carpetas y subcarpetas con os.walk
    # (Python Software Foundation, s. f.)
    #PARA CADA carpeta y subcarpeta DENTRO DE carpeta
    for ruta_actual, subcarpetas, archivos in os.walk(carpeta):
        #PARA CADA archivo DENTRO DE la carpeta actual
        for archivo in archivos:
            total_archivos_revisados = total_archivos_revisados + 1
            nombre_archivo = archivo.lower()
            #SI nombre_buscado ESTA CONTENIDO en el nombre del archivo ENTONCES
            if nombre_buscado.lower() in nombre_archivo:
                #SI no se pidio extension O el archivo TERMINA con la extension
                if extension == "" or nombre_archivo.endswith(extension):
                    #GUARDAR ruta completa del archivo en resultados
                    resultados.append(os.path.join(ruta_actual, archivo))
                    total_encontrados = total_encontrados + 1

    #EVITAR DIVISION ENTRE CERO SI NO SE REVISO NINGUN ARCHIVO
    if total_archivos_revisados == 0:
        porcentaje_coincidencia = 0
    else:
        porcentaje_coincidencia = (
            total_encontrados * 100) / total_archivos_revisados

    return resultados, total_encontrados, porcentaje_coincidencia


def guardar_reporte(carpeta, nombre_buscado, extension, resultados,
                    total_encontrados, porcentaje_coincidencia):
    # Escribe el reporte de la busqueda en un archivo (modo w)
    with open("reporte_busqueda.txt", "w", encoding="utf-8") as reporte:
        reporte.write("Carpeta: " + carpeta + "\n")
        reporte.write("Nombre buscado: " + nombre_buscado + "\n")
        reporte.write("Extension: " + extension + "\n")
        reporte.write("Total encontrados: " + str(total_encontrados) + "\n")
        reporte.write(f"Porcentaje: {porcentaje_coincidencia:.2f}%\n")
        for ruta in resultados:
            reporte.write(ruta + "\n")


def mostrar_reporte():
    # Lee el reporte guardado y lo muestra en pantalla (modo r)
    with open("reporte_busqueda.txt", "r", encoding="utf-8") as reporte:
        for linea in reporte:
            print(limpiar_texto(linea))


def principal():
    # Pide los datos al usuario y muestra los resultados
    carpeta = limpiar_texto(input("Introduce la ruta de la carpeta: "))
    while not os.path.isdir(carpeta):
        print("La carpeta no existe, intenta de nuevo")
        carpeta = limpiar_texto(input("Introduce la ruta de la carpeta: "))

    nombre_buscado = limpiar_texto(input("Introduce el archivo: "))
    while nombre_buscado == "":
        print("El nombre no puede estar vacio")
        nombre_buscado = limpiar_texto(input("Introduce el archivo: "))

    extension = normalizar_extension(
        input("Introduce la extension (Enter para todas): "))

    resultados, total_encontrados, porcentaje_coincidencia = \
        buscar_archivos(carpeta, nombre_buscado, extension)

    if total_encontrados == 0:
        print("No se encontraron archivos")
    else:
        print("total encontrados:", total_encontrados)
        for ruta in resultados:
            print(ruta)

        print(f"porcentaje de coincidencia: {porcentaje_coincidencia:.2f}%")

    guardar_reporte(carpeta, nombre_buscado, extension, resultados,
                    total_encontrados, porcentaje_coincidencia)
    print("Reporte guardado:")
    mostrar_reporte()


principal()