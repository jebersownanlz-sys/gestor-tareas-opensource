# Gestor de Tareas - Proyecto Open Source
import json
import os

ARCHIVO = "tareas.json"


def cargar_tareas():
    """Lee las tareas del archivo; si no existe o esta dañado, devuelve una lista vacia."""
    if not os.path.exists(ARCHIVO):
        return []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("  Aviso: el archivo de tareas estaba dañado, se empieza con una lista vacia.")
        return []


def guardar_tareas(tareas):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(tareas, f, ensure_ascii=False, indent=2)


def mostrar_tareas(tareas):
    if not tareas:
        print("\nNo hay tareas todavia.")
        return
    print("\n--- Tus tareas ---")
    for i, t in enumerate(tareas, start=1):
        estado = "[x]" if t["hecha"] else "[ ]"
        print(f"{i}. {estado} {t['titulo']}")


def pedir_numero(mensaje, maximo):
    """Pide un numero de tarea valido entre 1 y maximo."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit() and 1 <= int(texto) <= maximo:
            return int(texto) - 1
        print(f"  Escribe un numero entre 1 y {maximo}.")


def agregar_tarea(tareas):
    titulo = input("Nombre de la tarea: ").strip()
    if not titulo:
        print("  La tarea no puede estar vacia.")
        return
    tareas.append({"titulo": titulo, "hecha": False})
    guardar_tareas(tareas)
    print("Tarea agregada!")


def completar_tarea(tareas):
    if not tareas:
        print("\nNo hay tareas para completar.")
        return
    mostrar_tareas(tareas)
    i = pedir_numero("Numero de la tarea a completar: ", len(tareas))
    tareas[i]["hecha"] = True
    guardar_tareas(tareas)
    print("Tarea completada!")


def eliminar_tarea(tareas):
    if not tareas:
        print("\nNo hay tareas para eliminar.")
        return
    mostrar_tareas(tareas)
    i = pedir_numero("Numero de la tarea a eliminar: ", len(tareas))
    eliminada = tareas.pop(i)
    guardar_tareas(tareas)
    print(f"Se elimino: {eliminada['titulo']}")


def main():
    tareas = cargar_tareas()
    print("=== Gestor de Tareas Open Source ===")
    while True:
        print("\n1. Ver tareas")
        print("2. Agregar tarea")
        print("3. Completar tarea")
        print("4. Eliminar tarea")
        print("5. Salir")
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            mostrar_tareas(tareas)
        elif opcion == "2":
            agregar_tarea(tareas)
        elif opcion == "3":
            completar_tarea(tareas)
        elif opcion == "4":
            eliminar_tarea(tareas)
        elif opcion == "5":
            print("Hasta luego!")
            break
        else:
            print("Opcion no valida, elige del 1 al 5.")


if __name__ == "__main__":
    main()
