#VARIABLES NUMERICAS
#Observaciones:
#   1. Las variables nunca comenzaran con numeros, mas sí las aceptan en cualquier otra posicion.
#   2. Acepta caracteres como "_" , 
#   3. Si defines una variable 2 veces, la ultima se sobreescribirá a la primera que se borrará.
#   3.1. Si se borraran ambas variables, se ejecutará la ultima porque se queda en la memoria.
#   4. El conteo de los elementos comienza en 0
#Definir tipos de variables
#Los numeros con decimales (en este caso con punto) son llamados float
#Los numeros enteros o sin decimales son llamados integer(int)
#Los numeros conplejos son llamados complex
#Los textos son llamdas strings(str) --> van entre ' ' o " " o ''' '''
#Los valores lógicos son llamados bolenaos(bool)

#Para ejecuctar hay varias formas:
#   1. Dependiendo del IDE(entorno de desarollo integrado) habrá un boton para ejecutar la celda.
#   2. (shift + enter) * n : ejecutar la celda seleccionada y avanza n veces a la siguiente.
#   3. ctrl + enter: ejecutar la celda seleccionada y se queda en la misma celda.
#   4. Dependiendo del IDE(entorno de desarollo integrado) habrán otros botones para ejecutar de otras maneras las celdas.
# 
#Ejemplo
a = 1.2
print(a)

#¿Como saber a que clase pertenece una variable?
#Hay maneras:
#   1. *la variable*.__class__       ---> .__class__ es un atributo
#   2. type(*la variable*)


#Complemento:
# .zfill(): cantidad de numeros enteros que se observen: si no llega a lo querido, se rellena con ceros
a.__class__
type(a)

a1 = a + 5
a1
a1.__class__

b = 1
b.__class__

#Multiplicacion (*)
n1 = b * 5
print(n1)
n1.__class__

#Potencia (**)
n2 = n1**2
print(n2)

#Complejos(j)
c = 2+3j
print(c)
c.__class__

#textos
s1= "Jesús"
print(s1)

s2 = s1 + " y " + "Cuycita"
print(s2)

s3 = s2*3
print(s3)

3<5
5<3
b1 = 5
b2 = 9

b3= b1<b2
print(b3)


x = '1'
print(type(x))
print(type(int(x)))
print(type(float(x)))
print(type(bool(x)))


#ESTRUCTURAS DE DATOS
#Secuencias
#Tuples(con o sin parentesis) no se puede modificar por si sola
t1 = 2,2,3,5,6,7,8,9,0,0,'Hola'
print(t1)
t1 =(2,2,3,5,6,7,8,9,0,0,'Hola')
print(t1)
t1.__class__
t2 =(2,2,3,5,6,7,8,'Hola','GAAAAA')



x = (4,3,2,1)
y = sorted(x) #sorted: ordena de menor a mayor "[]" y se convierte en un lista
type(y) 
print(y)
x = tuple(y)
print(x)

t3 = t1 + t2 ; t3 # ; : presiona enter 


#Listas (con corchetes) (list)
x = [5,7,3,1,9]
print(x)
x.sort() #ordena de menor a mayor sin necesidad de definir otra nueva variable antes.
x

l1 = [1,2,3,4,5,6,7,8,9,'s']
type(l1)
list
print(type(t1))
print(type(list(t1))) 

# Dictionary("{  }")(dict)
# Es la forma base de un dataframe
# FORMA BASE: Dictionary{"key=llave": [lista] , ...}
#       Acceso a una parte del diccionario: *nombre de la variable*[*nombre de la llave*]
#       Acceso a una parte especifica de la llave: *nombre de la variable*[*nombre de la llave*][*numero de orden al que quieres llamar (comienza del 0)*]
# Dictionary{}: dataframe: "key=llave": lista

d1= {"nombres": ["Andre","Claudia","stefany"], "edad": [22,20,21], "ciudad":["Lima","Lima","Lima"]}
d1
type(d1)
d1["ciudad"]
d1["nombres"][0]

#Otros: 
# SET(elimina los numros repetidos): son conjuntos
set1= {1,2,3,4,5,6,7}
set2= set({9,8,7,6})
print(set2)

#INDEXACION Y SLICING
l1
#contar elementos: len()
len(l1)

#seleccionar un elemento: *nombre de lista*[*numero de orden del elemento*]
l1[1]

#seleccionar rangos: *nombre de lista*[*numero de orden del elemento de inicio* : *numero de orden del elemento de inicio*]
l1[0:5]
#seleccionar rangos: *nombre de lista*[*numero de orden del elemento de inicio* : *numero de orden del elemento de inicio*:*numero de saltos*]
#       si no pones un fin o lo dejas en blanco, se supondrá que es el ultimo numero
l1[0::2]
l1[0:10:2]


#ESTRUCTURAS DE CONTROL
#IF: condicional para V/F
#if *Valor de verdadero o falto*:
#   #pones lo que quieres
#-----------------------------
#  Si despues del if es falso:
# if *Valor de verdadero o falto*:
#   #pones lo que quieres
#elfi *Valor de verdadero o falto*:
#   #pones lo que quieres
# y asi sucesivamente hasta
#else *Valor de verdadero o falto*:
#   #pones lo que quieres
a = 7

if a > 8:
    #algo
    print('6 es un número real')
elif a > 7:
    #algo
    print('KLK MMGAVAZO')
else:
    #algo
    print('POR FIN')
    

#FOR: darle un valor a una variable entre el rango de 
#for *variable* in *lo que quieras como : range(*rango*):
for somevaraible in range(5):
    print(somevaraible)
    

#WHILE: modificar una condicion hasta una determinada condicion.
#*una variable*
#while *condicion*:
#    print(*variable*)
#    *entonces*

i = 1
while i < 10:
    print(i)
    i = i + 2
    

#----FUNCIONES--------------
#Para crear una funcion se usa el comando DEF
# def *nombre de tu variable*():
# u opcional: def *nombre de tu variable*(*ponerle tus imputs*):
def miprimerafuncion(input = 1 , imput= 5):
    #operaciones
    #operaciones
    print('se está ejecutando la funcion')
    return input1 + input2

resultado = miprimerafuncion()