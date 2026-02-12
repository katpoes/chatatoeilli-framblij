def print_projects(projects):
    for project in projects:
        status = "Gesloten" if project.closed else "Open"
        print(f"\nProject: {project.name}")
        print(f"Status: {status}")
        print(f"Aantal taken: {len(project.tasks)}")


def print_tasks(project):
    for task in project.tasks:
        print(f"\nTitel: {task.title}")
        print(f"Status: {task.status}")
        print(f"Prioriteit: {task.priority}")
