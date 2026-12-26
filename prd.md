Problem statement:
I need some way to create my tasks and keep track of changes.

 Scope:
I should be able to 
add a task, 
delete a task, 
see all the tasks, 
Mark complete
see a task with a particular ID

Endpoints : 
PUT /tasks creates a task
GET /tasks lists all the tasks
PATCH /tasks/{id} update task
GET /tasks/{id} list one  task
DELETE /tasks/{id} delete task

Datamodel:
Taskname : str
Id : uniq
Is_done : str or bool
Taskdesc : str 
Created_at : datetime
Updated_at : datetime
