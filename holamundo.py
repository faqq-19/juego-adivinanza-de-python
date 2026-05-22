
# SINTAXIS DE PYTHON 

""""
Son las reglas que se deben seguir al escribir el codigo para que sea valido y se interprete correctamente

Indentacion:

Es el "espacio en blanco" llamada tabulacion o sangria al comienzo de una linea de codigo.
El scope / alcance de una estructura no se delimitará por llaves como otros lenguajes sino a traves de la indentacion
"""

# VARIABLES

""""
Contenedores que almacenan datos que pueden cambiar durante la ejecucion de un programa. 
Cada VARIABLE tiene un nombre unico y un valor asignado. Para poder aplicar ese valor se usa el operador =

"""

"""x = 5
nombre = "Juan"
y = str(x)

print(x)
print(nombre)
print(y)
"""
"""""
#NOMBRES PERMITIDOS
#
#VALIDO: Si comienza con una letra y sin caracteres especiales especiales
from encodings.punycode import T
from operator import truediv
from xmlrpc.client import boolean


mivariable = "Texto"

#VALIDO: Si comienza con una letra y guiones bajos intermendios
mi_variable = "texto"

#VALIDO: Comenzar con _
_mi_variable = "texto"

#VALIDO: camelCase
miVariable = "texto"

#VALIDO: todo mayusc
MIVARIABLE = "texto"

#VALIDO: numeros pero no al comienzo
mivariable2 = "texto"

#INVALIDO: comenzar con numeros
#INVALIDO: usar guion medio -
#INVALIDO: usar espacio
#INVALIDO: usar simbolo $

# ----------------
# ----------------
#TIPOS DE DATOS
# ----------------
# ----------------

# ----------------
#TEXTO: 
# ----------------

#- str (cadena de caracteres)
texto = "cadena de caracteres"

# ----------------
#NUMERICOS
# ----------------

#- int (entero)
numero_entero = 10
#- float  (flotante)
numero_flotante = 3.14
#- complex (complejo)
numero_complejo = 2 + 3j

# ----------------
#SECUENCIA
# ----------------

#list(lista) [coleccion ordenada y mutable]
lista = [1,2,3,4]
#- tuple (tupla) [coleccion ordenada y inmutable]
tupla = (1,2,3)
# -range (rango) [secuencia inmutable de NUMEROS]
rango = range(0,20)

# ----------------
#MAPPING TYPE (MAPEO)
# ----------------

#-dict (diccionario) [coleccion no ordenada de pares clave valor]
diccionario = {
    "nombre": "Sergie", 
    "Edad": 34
    }

# ----------------
#SET TYPES (CONJUNTO)
# ----------------

#- set (conjunto) [coleccion no ordenada y mutable de elemonots UNICOS (no permite repetir)]
conjunto = {1,2,3,4}

#- frozenset (conjunto inmutable) [Conjunto inmutable]

conjunto_inmutable = frozenset({1,2,3,4})

# ----------------
# BOOLEAN TYPES (BOOLEANO)
# ----------------

#- boolean [puede ser verdadero o falso]
booleano = True
booleano2 = False

# ----------------
#BINARY TYPES (BINARIO)
# ----------------

# - bytes [una secuencia inmutable de bytes]
bytes_data = b"datos"

# - bytearray (array de bytes)[ Una secuencia mutable de bytes]
bytearray_data = bytearray(b"datos")

# - memoryview (vista de memoria)[permite acceder a la memoria de objetos de bytes sin hacer una copia]
memoria = memoryview(b"datos")

# ----------------
#NULL/NONE (NULO)
# ----------------

# NoneType (nulo) [Representa la ausencia de valor o la no definicion de valor en una variable]
nulo = None
"""""
# ----------------
# ----------------

#CASTEO: Cambiar el dato de uno a otro

# ----------------
# ----------------
"""¿Como se castea? Para cambiar tipo de dato: tipodedato("el dato original")
    Con type podemos saber que tipo de dato se esta casteando
   
variable1 = "Texto"
variable2 = "1235456"
variable3 = "Texto123"

variable4 = 10
variable5 = 2.3
variable6 = 3j



print(type(variable1)) #<class 'str'>
print(type(int(variable2))) #<class 'str'>
print(type(variable3)) #<class 'str'>
print(type(variable4)) #<class 'int'>
print(type(variable5)) #<class 'float'>
print(type(variable6)) #<class 'complex'>
 """

# rangos de aleatoriedad

#se utiliza la funcion "random" para elegir un dato aleatorio 
import random

# para obtener el dato dentro de un rango determinado se utiliza el sufijo "randrange":
"""
x = random.randrange(1,15)

print(x)
"""

#para obtener el dato entre 0 y 1 se utiliza el sufijo "random" seguido de ():
"""
x = random.random()

print(x)
"""

#para que el dato sea un entero se utiliza el sufijo "randint" seguido de ():

x = random.randint(1,10)

print(x)