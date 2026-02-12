def validate_project_name(name, existing_projects):
    if not name.strip():
        raise ValueError("Projectnaam mag niet leeg zijn.")
    if name in existing_projects:
        raise ValueError("Projectnaam moet uniek zijn.")


def validate_task_title(title, project):
    if not title.strip():
        raise ValueError("Titel mag niet leeg zijn.")
    for task in project.tasks:
        if task.title == title:
            raise ValueError("Titel moet uniek zijn binnen het project.")


def validate_priority(priority):
    if priority not in ["laag", "normaal", "hoog"]:
        raise ValueError("Prioriteit moet laag, normaal of hoog zijn.")
