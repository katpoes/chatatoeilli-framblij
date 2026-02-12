from datetime import datetime


class Task:
    def __init__(self, title, description=None, priority="normaal"):
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "nieuw"
        self.created_at = datetime.now()
        self.completed_at = None

    def mark_bezig(self):
        if self.status == "nieuw":
            self.status = "bezig"
        else:
            raise ValueError("Taak kan alleen van 'nieuw' naar 'bezig'.")

    def mark_afgerond(self):
        if self.status == "bezig":
            self.status = "afgerond"
            self.completed_at = datetime.now()
        else:
            raise ValueError("Taak kan alleen van 'bezig' naar 'afgerond'.")


class Project:
    def __init__(self, name, description=None):
        self.name = name
        self.description = description
        self.tasks = []
        self.closed = False

    def add_task(self, task):
        if self.closed:
            raise ValueError("Kan geen taak toevoegen aan een gesloten project.")
        self.tasks.append(task)

    def close_project(self):
        if any(task.status != "afgerond" for task in self.tasks):
            raise ValueError("Niet alle taken zijn afgerond.")
        self.closed = True
