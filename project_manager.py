from models import Project
from validators import validate_project_name


class ProjectManager:
    def __init__(self):
        self.projects = {}

    def create_project(self, name, description=None):
        validate_project_name(name, self.projects)
        project = Project(name, description)
        self.projects[name] = project

    def list_projects(self):
        return self.projects.values()

    def get_project(self, name):
        if name not in self.projects:
            raise ValueError("Project bestaat niet.")
        return self.projects[name]
