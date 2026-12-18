def validate_task_title(title):
    if not title or not title.strip():
        return false, "title cannot be empty"