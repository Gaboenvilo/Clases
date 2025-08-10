"""Diccionario en Python"""

"""
Los nombres de los key(llaves) van ir escritos siempre en minúsculas (por convención)
"""

estudiante = {"nombre":"Matías", "edad": 26, "promedio": 17}


estudiante['distrito'] = "San Isidrio"
del estudiante['edad']
del estudiante['promedio']

print("Diccionario actualizado: {}".format(estudiante))