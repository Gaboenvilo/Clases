"""Entrada y salida en Python"""

usuario = input("Usuario: ")
nombre = input("Nombre: ")
edad = input("Edad: ")

print("Su usuario es: {}". format(usuario))
print("Bienvenido/a: {}". format(nombre))
print("Su edad es: {}". format(edad))

actualizar = int(edad) + 5
print(actualizar)