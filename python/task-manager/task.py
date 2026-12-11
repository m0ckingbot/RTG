import uuid
from datetime import datetime, timezone

def generate_id():
    return str(uuid.uuid4())

def get_timestamp():
    return datetime.now(timezone.utc).isoformat()


def create_task(title) :
    timestamp = get_timestamp()
    

    task = {
        "id" : generate_id(),
        "title" : title,
        "completed" : False,
        "created_at" : timestamp,
        "updated_at" : timestamp,
        "completed_at" : None
    }
    
    return task
def delete_task(task_id, tasks) : 
    for task in tasks :
 
        if task["id"] == task_id:
            tasks.remove(task) 
            return True
    return False

def complete_task(task_id, tasks):
    timestamp = get_timestamp()
    for task in tasks:
        if task["id"] == task_id :
            task["completed"] = True
            task["completed_at"] = timestamp
            task["updated_at"] = timestamp
            return True
    return False


