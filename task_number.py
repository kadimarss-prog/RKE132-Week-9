def number_the_tasks(file_path):
    
    data_from_file = []
    
    with open(file_path, "r", encoding="UTF-8") as f:
        for line in f:
            data_from_file.append(line.strip())
   
    numbered_todo_list = []
    number = 1

    for element in data_from_file:
        numbered_line = f"{number}.{element}"
        numbered_todo_list.append(numbered_line)
        number = number + 1 # sama on number += 1

    with open(file_path, "w", encoding="UTF-8") as f:
        for element in numbered_todo_list:
            f.write(element + "\n")


number_the_tasks(r"C:\Users\37257\Documents\Python_projects\week_9\todo.txt")
