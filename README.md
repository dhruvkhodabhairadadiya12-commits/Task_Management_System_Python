# Task Management System 

## Overview
This is a  task management system built in Python.  
Users can create new tasks and see all existing tasks. mark tasks as done, and delete it.
It's key funcitons are add, view, mark as done and delete tasks.  
Tasks are stored persistently using a local JSON file (`tasks.json`).

## Features
- Add new tasks
- View all tasks
- Mark tasks using task id
- Delete tasks using task id
- Saves tasks automatically using file I/O

## How to Run
- Make sure Python 3 is installed.
- Place `taskManager.py` in a folder.
- run in terminal:
   python3 taskManager.py OR

   if you are using vs code, simply click on the coderunner button top right cornor.

## Files Created
- `tasks.json` file use to store tasks.

## Notes on Error Handling
- Task title must not empty.
- It handles invalid menu choices.
- Enter correct ids to do delete or to mark as complete.
- If `tasks.json` is missing, the program starts with an empty task list.
