"""
Intervención
Requisitos:
 - Dentro de una empresa se va a solicitar pedir
   - el nombre y apellido del empleado
   - Distrito de residencia
   - Sueldo
   - Cálculo del bono final: 3xsueldo - Sueldo/10
   - Todos estos datos se van a ingresar a un diccionario
   - Asignar a 3 variables los valores del diccionario
   - Mostrar por la terminal (output) el mensaje de: "'Nombre' 'Apellido', recibirá 'bono' soles de fin de año

OJO:
* Hora máxima de entrega 7pm
* Correo a enviar: docente.cerseu.unmsm@gmail.com
* Asunto: Intervención para práctica 02
* Adjuntar archivo py y captura de pantalla
"""

var_1 = input("Ingrese su nombre:" )
var_2 = input("Ingrese su apellido:" )
var_3 = input("Ingrese su distrito de residencia:" )
var_4 = int(input("Ingrese su sueldo:" ))


bono = (var_4*3 - var_4/10)

datos = {"nombre": var_1, "apellido": var_2, "bono": bono}

Nombre = datos["nombre"]
Apellido = datos["apellido"]
Bono = datos["bono"]

print("{} {}, recibirá {} soles de fin de año".format(Nombre, Apellido, Bono))

