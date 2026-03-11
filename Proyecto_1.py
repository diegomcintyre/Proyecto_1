import csv
#funciones

#lector de tareas csv (agrupa la fila 1 en la lista 0 de listas, la fila 2 en la lista 1 de listas y asi)

def tareas_a_lista():
    lista_tareas = []
    with open("pruebatareas.csv", newline="") as archivo: #en "archivo csv" poner el nombre del archivo csv que tiene que estar dentro de la misma carpeta que el código)
        lector = csv.reader(archivo)
        next(lector)  # salta la fila de encabezado
        next(lector)  # salta la segunda fila
        for fila in lector:
            lista_tareas.append(fila)
    return lista_tareas
    print(lista_tareas)  #borrar esto porque usa recursos

#lector de recursos csv (agrupa la fila 1 en la lista 0 de listas, la fila 2 en la lista 1 de listas y asi)
def recursos_a_lista():
    lista_recursos = []
    with open("pruebarecursos.csv", newline="") as archivo: #en "archivo csv" poner el nombre del archivo csv que tiene que estar dentro de la misma carpeta que el código)
        lector = csv.reader(archivo)
        next(lector)  # salta la fila de encabezado
        next(lector)  # salta la segunda fila
        for fila in lector:
            lista_recursos.append(fila)
    return lista_recursos
    print(lista_recursos)  #borrar esto porque usa recursos

def optimizar1 (lista_tareas, lista_recursos):
    tareas = []
    tiempos = []
    tipo_t = []
    recursos = []
    tipo_r = []
#tareas debe ser una lista (tarea, tiempo, tipo)
#recursos debe ser una lista (recursos, tipo)

    for i in lista_tareas:
        if len(i) >= 3:
            tareas.append(i[0])
            tiempos.append(i[1])
            tipo_t.append(i[2])

    for j in lista_recursos:
        if len(j) >= 2:
            recursos.append(j[0])
            tipo_r.append(j[1])

    print("tareas",tareas)
    print("tiempos",tiempos)
    print("tipo de tarea",tipo_t)
    print("recursos",recursos)
    print("tipo de recursos",tipo_r)

# codigo para optimizar

tarea = tareas_a_lista()
recurso = recursos_a_lista()
datos = optimizar1(tarea, recurso)



# codigo para ver el tiempo