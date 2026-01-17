
import json
import os

fileName = "tasks.json"

tasksList = []


def loadTasks():
    global tasksList

    if not os.path.exists(fileName):
        tasksList = []
        return

    try:
        with open(fileName, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                tasksList = data
            else:
                tasksList = []
    except json.JSONDecodeError:
        print("Error: tasks file is not readable (invalid JSON). Starting with an empty list.")
        tasksList = []
    except Exception as e:
        print("Error: could not load tasks. Reason:", e)
        tasksList = []


def saveTasks():
    try:
        with open(fileName, "w", encoding="utf-8") as file:
            json.dump(tasksList, file, indent=2)
    except Exception as e:
        print("Error: could not save tasks. Reason:", e)


def getNextId():
    if len(tasksList) == 0:
        return 1
    maxId = 0
    for task in tasksList:
        if task.get("id", 0) > maxId:
            maxId = task.get("id", 0)
    return maxId + 1


def addTask():
    title = input("Enter task title: ").strip()

    if title == "":
        print("Error: task title cannot be empty.")
        return

    newTask = {
        "id": getNextId(),
        "title": title,
        "completed": False
    }

    tasksList.append(newTask)
    saveTasks()
    print("Task added successfully.")


def viewTasks():
    if len(tasksList) == 0:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for task in tasksList:
        status = "Done" if task.get("completed") else "Pending"
        print(f"ID {task.get('id')} - {task.get('title')} [{status}]")
    print("")  # blank line


def findTaskById(taskId):
    for task in tasksList:
        if task.get("id") == taskId:
            return task
    return None


def markTaskCompleted():
    if len(tasksList) == 0:
        print("No tasks available to complete.")
        return

    taskIdText = input("Enter task ID to mark as completed: ").strip()

    try:
        taskId = int(taskIdText)
    except ValueError:
        print("Error: please enter a valid number for task ID.")
        return

    task = findTaskById(taskId)
    if task is None:
        print("Error: task ID not found.")
        return

    if task.get("completed") is True:
        print("alredy done.")
        return

    task["completed"] = True
    saveTasks()
    print("Task marked as completed.")


def deleteTask():
    if len(tasksList) == 0:
        print("No tasks available to delete.")
        return

    taskIdText = input("Enter task ID to delete: ").strip()

    try:
        taskId = int(taskIdText)
    except ValueError:
        print("Error: please enter a valid number for task ID.")
        return

    task = findTaskById(taskId)
    if task is None:
        print("Error: task ID not found.")
        return

    tasksList.remove(task)
    saveTasks()
    print("Task deleted successfully.")


def showMenu():         
    print("------- Task Management System -------")
    print("1) Add new task")
    print("2) View tasks")
    print("3) Mark task as completed")
    print("4) Delete task")
    print("5) Exit")


def main():
    loadTasks()

    while True:
        showMenu()
        choose = input("Choose an option (1-5): ").strip()

        if choose == "1":
            addTask()
        elif choose == "2":
            viewTasks()
        elif choose == "3":
            markTaskCompleted()
        elif choose == "4":
            deleteTask()
        elif choose == "5":
            print("Goodbye.")
            break
        else:
            print("Error: invalid option. Please choose a number from 1 to 5.")

        print("")  # spacing


if __name__ == "__main__":
    main()
