"""Listas en Python"""

"""
Listas,
count(): Cantidad de veces que se repite un elemento dentro de una lista
"""
var_1 = [1,1,2,2,3,3,3,4,5,5,5,5]

print("1 se repite {} veces".format(var_1.count(1)))

digit= [1,2,3,4,5]

for n in digit:
    print("{} se repite {} veces".format(n,var_1.count(n)))