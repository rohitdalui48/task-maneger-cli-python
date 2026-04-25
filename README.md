
# Task Tracker CLI

A lightweight command-line task management application built with Python. This project allows users to create, update, organize, and track tasks directly from the terminal while storing data locally in a JSON file.

## Project Reference

This project was built as part of the roadmap.sh backend project collection:

https://roadmap.sh/projects/task-tracker

## Features

* Add new tasks
* Update existing tasks
* Delete tasks
* Mark tasks as **in progress**
* Mark tasks as **done**
* List all tasks
* Filter tasks by status:

  * Done
  * Not Done
  * In Progress
* Persistent local storage using JSON
* Automatic file creation if storage file does not exist
* Graceful error handling for invalid inputs and edge cases

## Tech Stack

* **Language:** Python
* **Storage:** JSON File
* **Interface:** Command Line (CLI)

## Project Structure

```bash
task-tracker/
│── task.py
│── tasks.json
│── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/task-tracker.git
cd task-tracker
```

Make sure Python is installed:

```bash
python --version
```

## Usage

Run the application using:

```bash
python task.py <command> [arguments]
```

## Available Commands

### Add a Task

```bash
python task.py add "Complete Python project"
```

### Update a Task

```bash
python task.py update 1 "Complete advanced Python project"
```

### Delete a Task

```bash
python task.py delete 1
```

### Mark Task as In Progress

```bash
python task.py progress 1
```

### Mark Task as Done

```bash
python task.py done 1
```

### List All Tasks

```bash
python task.py list
```

### List Completed Tasks

```bash
python task.py list done
```

### List Pending Tasks

```bash
python task.py list todo
```

### List Tasks In Progress

```bash
python task.py list progress
```

## Example Output

```bash
ID: 1 | Task: Complete Python project | Status: Done
ID: 2 | Task: Learn File Handling | Status: In Progress
ID: 3 | Task: Build Portfolio | Status: Todo
```

## Data Storage

All tasks are stored in a local `tasks.json` file in the project directory.

Example:

```json
[
  {
    "id": 1,
    "task": "Complete Python project",
    "status": "done"
  }
]
```

## Error Handling

The application handles:

* Invalid task IDs
* Missing arguments
* Empty task list
* Missing JSON file
* Corrupted JSON data

## Learning Outcomes

This project demonstrates practical knowledge of:

* Python scripting
* Command-line argument handling
* File operations
* JSON data management
* CRUD operations
* Error handling
* Clean code structure

## Future Improvements

* Task priorities
* Due dates
* Search tasks
* Sorting options
* Colored terminal output
* Export to CSV
* Better UI formatting

## Author

**Rohit Dalui**

## License

This project is open-source and available under the MIT License.
