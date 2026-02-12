from models import Task
from validators import validate_task_title, validate_priority


class TaskManager:
    def create_task(self, project, title, description=None, priority="normaal"):
        validate_task_title(title, project)
        validate_priority(priority)
        task = Task(title, description, priority)
        project.add_task(task)

    def change_status(self, task):
        if task.status == "nieuw":
            task.mark_bezig()
        elif task.status == "bezig":
            task.mark_afgerond()
        else:
            raise ValueError("Status kan niet verder worden gewijzigd.")

    def delete_task(self, project, task):
        if task.status != "afgerond":
            raise ValueError("Alleen afgeronde taken mogen worden verwijderd.")
        project.tasks.remove(task)
