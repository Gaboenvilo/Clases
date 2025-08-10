"""Programación funcional"""

"""
Requisitos:
- Crear una función que multiplcará 4 valores (int y floats)
- La función tendrá un parámetro o que contendrá un valor
- Mostrar 2 casos donde se ingresó los valores donde uno no afectará el valor del parámetro
que ya contiene un valor y otro donde si lo estará afectando

correo: docente.cerseu.unmsm@gmail.com
asunto: partipación para práctica 02
tiempo máximo de entrega: media noche
"""
"""a,b,c y d parámetros de la función"""

def multi(a,b,c,d=80):
    return a*b*c*d

caso_sin = multi(1,2,3)
print(caso_sin)
caso_con = multi(1,2,3,4)
print(caso_con)
