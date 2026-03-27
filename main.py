from task_manager import TaskManager

def print_menu():
    print("\n --- Gestor de Tareas Inteligente ---")
    print("1. Agregar tarea")
    print("2. Listar tareas")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

def main():

  manager = TaskManager()
  while True:

    print_menu()

    choice = int(input("Elige una opción: "))

    match choice:
      case 1:
        descripcion = input("Descripción de la tarea: ")
        manager.add_task(description=descripcion)
      case 2:
        manager.list_tasks()
      case 3:
        task_id = input("ID de la tarea a completar: ")
        manager.complete_task(task_id)
      case 4:
        task_id = input("ID de la tarea a eliminar: ")
        manager.delete_task(task_id)
      case 5:
        print("Saliendo del programa...")
        break
      case _:
        print("Opción no válida. selecciona una opción del 1 al 5.")

if __name__ == "__main__":
  main()