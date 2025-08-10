"""Diccionario en Python"""

"""
values: obtener los valores de los keys de un diccionario
"""

base_datos = {"nombre":"Matías", "edad": 26, "promedio": 17}

base_datos_list = list(base_datos) # o base_datos.keys()

print(base_datos_list)

base_datos_values = list(base_datos.values())

print(base_datos_values)

print(base_datos)
base_datos_iterms = base_datos.items()

print(base_datos_iterms)