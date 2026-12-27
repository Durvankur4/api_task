created an API to update/create/fetch_all/delete task with the structure :
task = Task(
        id=str(uuid4()),
        title=payload,
        is_done=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )