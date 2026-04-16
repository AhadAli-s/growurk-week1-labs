# ===== Part 1 — Task Registry (dict) =====

task_registry = {}
 
 
def add_task(task_id, description, priority):
    if task_id in task_registry:          
        raise ValueError(f"Task '{task_id}' already exists.")
    task_registry[task_id] = {
        "description": description,
        "priority": priority,
    }
 
 
def get_task(task_id):
    if task_id not in task_registry:     
        raise KeyError(f"Task '{task_id}' does not exist.")
    return task_registry[task_id]
 
 
def remove_task(task_id):
    if task_id not in task_registry:
        raise KeyError(f"Task '{task_id}' does not exist.")
    return task_registry.pop(task_id) 

def list_tasks_by_priority():
    """Return task_ids sorted by priority, highest first.
    Time complexity: O(n log n) — Timsort over n tasks.
    """
    return sorted(                        
        task_registry.items(),
        key=lambda item: item[1]["priority"],
        reverse=True,                   
    )


# ===== Part 2 — Task Queue (collections.deque) =====


from collections import deque

task_queue = deque()
 
def enqueue_task(task_id):
    task_queue.append(task_id)            
 
 
def process_next_task():
    if not task_queue:
        return None
    return task_queue.popleft()


# ===== Part 3 — Completed Tasks (set) =====

completed_tasks = set()

def mark_complete(task_id):
    if task_id not in task_registry:
        raise KeyError(f"Task '{task_id}' does not exist in registry.")
    completed_tasks.add(task_id)      
    remove_task(task_id)

def is_complete(task_id):
    return task_id in completed_tasks

def get_pending_tasks(all_task_ids):
    return set(all_task_ids) - completed_tasks



# ===== Part 4 — Big-O Analysis =====

# Operation               | Structure  | Time      | Why?
# ----------------------- | ---------- | --------- | -----------------------------------------
# Add task by ID          | dict       | O(1) avg  | Hash function maps key → bucket directly
# Look up task by ID      | dict       | O(1) avg  | Same hash lookup; no iteration needed
# Check if task complete  | set        | O(1) avg  | Hash-based membership, unlike list O(n)
# Process next task(FIFO) | deque      | O(1)      | Doubly-linked; list.pop(0) shifts all items O(n)
# List tasks by priority  | dict+sort  | O(n log n)| Timsort over n items; unavoidable for full sort
# Remove task by ID       | dict       | O(1) avg  | Hash lookup then direct delete
