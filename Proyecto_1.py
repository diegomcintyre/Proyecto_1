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

def separar_datos (lista_tareas, lista_recursos):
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
datos = separar_datos (tarea, recurso)

print()
#print(tarea)

def agrupar_por_tipo(lista_tareas, lista_recursos): # agrupa los tipo A en una lista, los tipo b en otra y así en un diccionario
    resultado = {}

    for tarea in lista_tareas:
        for recurso in lista_recursos:
            if tarea[2] == recurso[1]:  # mismo tipo
                tipo = tarea[2]

                if tipo not in resultado:
                    resultado[tipo] = []

                resultado[tipo].append([tarea, recurso])

    return resultado

lista_tareas = tareas_a_lista()
lista_recursos = recursos_a_lista()

grupos = agrupar_por_tipo(lista_tareas, lista_recursos)
print(grupos)


def optimizar_asignacion(diccionario):
    resultado = {}

    for tipo, combinaciones in diccionario.items():

        tareas = []
        recursos = []

        # obtener tareas y recursos únicos
        for tarea, recurso in combinaciones:
            if tarea not in tareas:
                tareas.append(tarea)
            if recurso not in recursos:
                recursos.append(recurso)

        # estructura de recursos
        estado_recursos = {}
        for r in recursos:
            estado_recursos[r[0]] = {
                "recurso": r,
                "tareas": [],
                "tiempo_total": 0
            }

        # ordenar tareas por tiempo (mayor primero)
        tareas.sort(key=lambda x: float(x[1]), reverse=True)

        # asignar tarea al recurso con menor tiempo acumulado
        for tarea in tareas:
            recurso_menor = min(
                estado_recursos.values(),
                key=lambda x: x["tiempo_total"]
            )

            recurso_menor["tareas"].append(tarea)
            recurso_menor["tiempo_total"] += float(tarea[1])

        resultado[tipo] = list(estado_recursos.values())

    return resultado

lista_tareas = tareas_a_lista()
lista_recursos = recursos_a_lista()

diccionario = agrupar_por_tipo(lista_tareas, lista_recursos)

asignacion_final = optimizar_asignacion(diccionario)

print(asignacion_final)

#presentar en bonito
def imprimir_asignacion(asignacion):

    tiempos_globales = []

    for tipo, recursos in asignacion.items():
        print()
        print("TIPO", tipo)
        print("-"*40)

        for r in recursos:

            nombre_recurso = r["recurso"][0]
            tiempo_total = r["tiempo_total"]

            tiempos_globales.append(tiempo_total)

            print("Recurso:", nombre_recurso)
            print("Tareas asignadas:")

            for tarea in r["tareas"]:
                print("   -", tarea[0], "(tiempo:", tarea[1], ")")

            print("Tiempo total recurso:", tiempo_total)
            print()

    tiempo_total_sistema = max(tiempos_globales)

    print("="*50)
    print("TIEMPO TOTAL DEL SISTEMA:", tiempo_total_sistema)
    print("="*50)

imprimir_asignacion(asignacion_final)
