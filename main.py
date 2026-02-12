from project_manager import ProjectManager
from task_manager import TaskManager
from utils import print_projects, print_tasks

def main():
    project_manager = ProjectManager()
    task_manager = TaskManager()

    while True:
        print("\n1. Project aanmaken")
        print("2. Projecten tonen")
        print("3. Taak aanmaken")
        print("4. Status wijzigen")
        print("5. Project sluiten")
        print("6. Taak verwijderen")
        print("0. Stoppen")

        choice = input("Maak een keuze: ")

        try:
            if choice == "1":
                name = input("Projectnaam: ")
                desc = input("Omschrijving (optioneel): ")
                project_manager.create_project(name, desc)

            elif choice == "2":
                print_projects(project_manager.list_projects())

            elif choice == "3":
                name = input("Projectnaam: ")
                project = project_manager.get_project(name)
                title = input("Titel: ")
                desc = input("Beschrijving: ")
                priority = input("Prioriteit (laag/normaal/hoog): ")
                task_manager.create_task(project, title, desc, priority)

            elif choice == "4":
                name = input("Projectnaam: ")
                project = project_manager.get_project(name)
                print_tasks(project)
                title = input("Welke taak wil je wijzigen?: ")
                task = next(t for t in project.tasks if t.title == title)
                task_manager.change_status(task)

            elif choice == "5":
                name = input("Projectnaam: ")
                project = project_manager.get_project(name)
                project.close_project()

            elif choice == "6":
                name = input("Projectnaam: ")
                project = project_manager.get_project(name)
                print_tasks(project)
                title = input("Welke taak wil je verwijderen?: ")
                task = next(t for t in project.tasks if t.title == title)
                task_manager.delete_task(project, task)

            elif choice == "0":
                break

        except Exception as e:
            print("Fout:", e)


if __name__ == "__main__":
    main()
