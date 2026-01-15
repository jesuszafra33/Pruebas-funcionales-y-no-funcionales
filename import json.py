import json
import os

ARCHIVO = "tareas.json"

def cargar_tareas():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_tareas(tareas):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=4, ensure_ascii=False)

def crear_tarea(tareas, titulo):
    nueva = {
        "id": len(tareas) + 1,
        "titulo": titulo,
        "completada": False
    }
    tareas.append(nueva)

def editar_tarea(tareas, tarea_id, nuevo_titulo):
    for t in tareas:
        if t["id"] == tarea_id:
            t["titulo"] = nuevo_titulo

def eliminar_tarea(tareas, tarea_id):
    return [t for t in tareas if t["id"] != tarea_id]

def marcar_completada(tareas, tarea_id):
    for t in tareas:
        if t["id"] == tarea_id:
            t["completada"] = True

def filtrar_tareas(tareas, completadas):
    return [t for t in tareas if t["completada"] == completadas]

def mostrar_tareas(tareas):
    for t in tareas:
        estado = "✔" if t["completada"] else "✘"
        print(f'{t["id"]}. {t["titulo"]} [{estado}]')

def menu():
    print("\n1. Crear tarea")
    print("2. Editar tarea")
    print("3. Eliminar tarea")
    print("4. Marcar como completada")
    print("5. Ver pendientes")
    print("6. Ver completadas")
    print("0. Salir")

def main():
    tareas = cargar_tareas()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            crear_tarea(tareas, titulo)

        elif opcion == "2":
            mostrar_tareas(tareas)
            i = int(input("ID de la tarea: "))
            titulo = input("Nuevo título: ")
            editar_tarea(tareas, i, titulo)

        elif opcion == "3":
            mostrar_tareas(tareas)
            i = int(input("ID de la tarea: "))
            tareas = eliminar_tarea(tareas, i)

        elif opcion == "4":
            mostrar_tareas(tareas)
            i = int(input("ID de la tarea: "))
            marcar_completada(tareas, i)

        elif opcion == "5":
            mostrar_tareas(filtrar_tareas(tareas, False))

        elif opcion == "6":
            mostrar_tareas(filtrar_tareas(tareas, True))

        elif opcion == "0":
            guardar_tareas(tareas)
            break

        guardar_tareas(tareas)

if __name__ == "__main__":
    main()
