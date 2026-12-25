# Definir una lista
myList = [1, 2, 3, 4, 5]

# Consultar un elemento por índice
print("El elemento en el índice 2 es:", myList[2])

# Agregar elementos a la lista
myList.append(6)
print("Lista después de agregar un elemento:", myList)

# Modificar un elemento por índice
myList[1] = 10
print("Lista después de modificar el elemento en el índice 1:", myList)

# Eliminar un elemento de la lista por valor
myList.remove(3)
print("Lista después de eliminar el elemento 3:", myList)

# Eliminar un elemento de la lista por índice
del myList[0]
print("Lista después de eliminar el elemento en el índice 0:", myList)

# Vaciar la lista
myList.clear()
print("Lista después de ser vaciada:", myList)
