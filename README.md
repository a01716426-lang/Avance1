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
