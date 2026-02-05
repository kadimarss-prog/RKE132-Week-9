def add_task_to_file(file_path):
    
    new_task = "Celebrate small wins with a cookie."

    with open(file_path, "a", encoding="UTF-8") as f:
        f.write("\n" + new_task)

add_task_to_file(r"C:\Users\37257\Documents\Python_projects\week_9\todo.txt")