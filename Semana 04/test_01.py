paises = []

print("Mi lista de países, tiene los siguiente elmenetos: {}".format(paises))
print("Tamaño de mi lista {}".format(len(paises)))

"""Agregar datos a la lista"""

paises.append("Perú")
paises.append("España")
paises.append("Colombia")

print("Mi lista actualizada de paises, tiene los siguientes elementos: {}".format(paises))
print("Tamaño de mi lista actualizada: {}".format(len(paises)))

paises.append("Argentina")
print("Mi lista actualizada de paises, tiene los siguientes elementos: {}".format(paises))


#Usar específicamente un elemento de mi lista
pais = paises[0]
print("El primer elemento (0) de mi lista es: {}".format(paises[0]))