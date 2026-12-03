Avance 1 - Buscador de Archivos

BUSCADOR DE ARCHIVOS

En la actualidad, es común que todo usuario de un equipo inteligente almacene gran cantidad de archivos, distribuidos en carpetas, documentos, aplicaciones, entre otros. Con el paso del tiempo la tarea simple de buscar un archivo se vuelve algo tediosa al ser lenta y poco eficiente.

Ante esta problemática, presento el programa de un buscador de archivos, un programa que permita al usuario localizar rápidamente un archivo, que permita al usuario ingresar el nombre y ruta del archivo para que este localice en todas las carpetas y subcarpetas mostrando como resultado la ubicación del o los archivos que coincidan con lo buscado.

Este proyecto tiene como propósito aplicar los conocimientos adquiridos en algoritmos y fundamentos de programación.

Para esta primera entrega, se entrega el pseudocódigo del programa capaz de encontrar archivos por coincidencias en su nombre, con posibilidad de mejora y expansión a futuras entregas.

EL CÓDIGO SE ENCUENTRA EN OTRO ARCHIVO DEL REPOSITORIO EN EL ARCHIVO "Avance1_BuscadorDeArchivos". 

- Programa Fase 1: Entregado /
- Programa Fase 2: Entregado /
- Programa Fase 3: Entregado /
- Programa Fase 4: Entregado /
- Programa Fase 5: Entregado /
- Programa Fase 6: Entregado /
- Programa Fase 7: Entregado /
- Programa Fase 8: Entregado /
- Programa Fase 9: Entregado /

Se introduce un nuevo archivo con el nombre de "pseudocodigo.md" donde se guardará el pseudocódigo.
Al archivo "Avance1_BuscadorDeArchivos.py" se le cambiará el pseudocódigo a código además de cambiar el nombre del archivo a "buscador_de_archivos.py".
Especifico que en el código dejé líneas con "#" para entender mejor lo que se está realizando, (no contienen código).

Justificación sobre las listas anidadas (matrices) Avance 7

En mi proyecto decidí no usar listas anidadas porque no las necesito. Mi
programa busca archivos por nombre dentro de una carpeta y sus subcarpetas,
y cuando encuentra uno solo guarda su ruta. Como es un solo dato por
archivo, con una lista normal (resultados) me alcanza para guardar, contar y
mostrar los resultados.
Entendí que una matriz sirve cuando de cada elemento se guardan varios datos,
por ejemplo la ruta, la extensión y el tamaño de cada archivo, donde cada
fila sería un archivo y cada columna un dato. Mi programa no guarda esos
datos, así que si usara una matriz solo haría el código más complicado sin
que el programa funcione mejor.

## COMO USAR EL BUSCADOR DE ARCHIVOS EL CODIGO
Este programa busca archivos por nombre dentro de una carpeta y todas sus subcarpetas. Permite filtrar por extensión, muestra cuántos archivos coinciden y guarda un reporte en un archivo de texto.

### Requisitos
- Python 3 instalado.
- No se necesita instalar ninguna biblioteca externa (solo se usa `os`, que ya viene con Python).

### Pasos

1. **Descarga** el archivo `buscador_de_archivos.py` y guárdalo en una carpeta de tu computadora.
2. **Abre una terminal** en esa carpeta (o ábrelo en VS Code).
3. **Ejecuta el programa**:
   ```
   python buscador_de_archivos.py
   ```
   En VS Code también puedes presionar el botón de "Run Python File".
4. **Escribe la ruta de la carpeta** donde quieres buscar, por ejemplo `C:\Users\nico2\Pictures`. Puedes pegarla con o sin comillas. Si la carpeta no existe, el programa te lo avisa y te la vuelve a pedir.
5. **Escribe el nombre (o parte del nombre)** del archivo que buscas, por ejemplo `escudo`. No distingue mayúsculas de minúsculas y no puede quedar vacío.
6. **Escribe la extensión** si quieres filtrar por tipo de archivo (por ejemplo `png` o `.png`). Presiona Enter si quieres buscar en todos los tipos.
7. **Revisa el resultado**: el programa muestra el total de archivos encontrados, la ruta completa de cada uno y el porcentaje de coincidencia (archivos encontrados entre archivos revisados).
8. **Consulta el reporte**: al terminar, el programa guarda `reporte_busqueda.txt` en la carpeta desde donde lo ejecutaste y lo muestra en pantalla. Cada búsqueda reemplaza el reporte anterior.

### Ejemplo de ejecución
Introduce la ruta de la carpeta: C:\Users\nico2\Pictures
Introduce el archivo: escudo
Introduce la extension (Enter para todas):
total encontrados: 1
C:\Users\nico2\Pictures\escudo.png
porcentaje de coincidencia: 0.63%
Reporte guardado:
Carpeta: C:\Users\nico2\Pictures
Nombre buscado: escudo
Extension:
Total encontrados: 1
Porcentaje: 0.63%
C:\Users\nico2\Pictures\escudo.png
```



## Funciones nuevas usadas en el proyecto y referencias
Estas son las funciones que usé y que no son operaciones básicas del lenguaje, con lo que hace cada una, dónde la uso en mi programa y por qué.

| Función | Qué hace | Dónde la uso | Por qué |
|---|---|---|---|
| `os.walk(carpeta)` | Recorre un árbol de carpetas y entrega, por cada una, la ruta de la carpeta, la lista de sus subcarpetas y la lista de sus archivos. | `buscar_archivos` | Para revisar la carpeta indicada y todas sus subcarpetas sin escribir la recursión a mano. |
| `os.path.join(ruta, nombre)` | Une una ruta y un nombre con el separador correcto del sistema operativo. | `buscar_archivos` | Para guardar la ruta completa de cada archivo encontrado. |
| `os.path.isdir(ruta)` | Regresa `True` si la ruta es una carpeta que existe. | `principal` | Para validar la carpeta y volver a pedirla con un `while` si no existe. |
| `str.strip()` | Quita los espacios (o los caracteres indicados) al inicio y al final de un texto. | `limpiar_texto` | Para quitar espacios y comillas, por ejemplo cuando se pega una ruta copiada de Windows. |
| `str.startswith()` y `str.endswith()` | Regresan `True` si el texto empieza o termina con lo indicado. | `normalizar_extension` y `buscar_archivos` | Para revisar si la extensión ya trae el punto y para filtrar los archivos por tipo. |
| `open()` con `with` | Abre un archivo en el modo indicado (`"r"` leer, `"w"` escribir, `"a"` agregar) y lo cierra solo al terminar. | `guardar_reporte` y `mostrar_reporte` | Para guardar el reporte de la búsqueda y leerlo después, sin olvidar cerrar el archivo. |
### Referencias
Python Software Foundation. (s. f.). *os — Miscellaneous operating system interfaces*. Python 3 documentation. Recuperado el 2 de diciembre de 2026, de https://docs.python.org/3/library/os.html#os.walk
Python Software Foundation. (s. f.). *os.path — Common pathname manipulations*. Python 3 documentation. Recuperado el 2 de diciembre de 2026, de https://docs.python.org/3/library/os.path.html
Python Software Foundation. (s. f.). *Built-in Types: String methods*. Python 3 documentation. Recuperado el 2 de diciembre de 2026, de https://docs.python.org/3/builtins/stdtypes.html#string-methods
Python Software Foundation. (s. f.). *Built-in functions: open*. Python 3 documentation. Recuperado el 2 de diciembre de 2026, de https://docs.python.org/3/builtins/functions.html#open
Python Software Foundation. (s. f.). *Input and output: Reading and writing files*. The Python tutorial. Recuperado el 2 de diciembre de 2026, de https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files



Agrego las fuentes de la sección agregada e investigada de líneas 9-20.
- Python Software Foundation. (s. f.). os — Miscellaneous operating system interfaces: os.walk. https://docs.python.org/3/library/os.html#os.walk
- W3Schools. (s. f.). Python os.walk() method. https://www.w3schools.com/python/ref_os_walk.asp
- TutorialsPoint. (s. f.). Python os.walk() method. https://www.tutorialspoint.com/python/os_walk.htm
- leyaa.ai. (s. f.). How to use os.walk in Python: Syntax and examples. https://leyaa.ai/codefly/learn/python/qna/how-to-use-os-walk-in-python
- Ortiz, A., & Martínez, Y. (s. f.). Convenciones de estilo para Python [Material de curso]. TC1028 Pensamiento Computacional para Ingeniería, Tecnológico de Monterrey.
- van Rossum, G., Warsaw, B., & Coghlan, N. (2001). PEP 8 – Style guide for Python code. https://peps.python.org/pep-0008/

Agrego las fuentes investigadas para las cadenas strings
- Python Software Foundation. (s. f.). Built-in types: String methods. Python3 documentation. Recuperado el 15 de noviembre de 2026, de https://docs.python.org/3/library/stdtypes.html#string-methods
- Python Software Foundation. (s. f.). os.path: Common pathname manipulations. Python 3 documentation. Recuperado el 15 de noviembre de 2026, de https://docs.python.org/3/library/os.path.html
- Python Software Foundation. (s. f.). os: Miscellaneous operating system interfaces (os.walk). Python 3 documentation. Recuperado el 15 de noviembre de 2026, de https://docs.python.org/3/library/os.html#os.walk
- W3Schools. (s. f.). Python String Methods. Recuperado el 15 de noviembre de 2026, de https://www.w3schools.com/python/python_strings_methods.asp

Agrego las fuentes investigadas para manejo de archivos
- Python Software Foundation. (s. f.). Input and output: Reading and writing files. The Python tutorial. Recuperado el 22 de noviembre de 2026, de https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
- Python Software Foundation. (s. f.). Built-in functions: open. Python 3 documentation. Recuperado el 22 de noviembre de 2026, de https://docs.python.org/3/library/functions.html#open
____________________________________________

- Nicolás Fernández Ocaña
- A01716426
- Fundamentos de Programación
