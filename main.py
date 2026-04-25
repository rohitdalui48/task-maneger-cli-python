import argparse, random, string, json, datetime, tabulate
from typing import Final, List, Dict

database: Final = "database.json"


def get_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="task managener")
    subparser = parser.add_subparsers(dest="operation")

    add_parser = subparser.add_parser("add", description="add tasks")
    add_parser.add_argument("task", type=str)

    list_parser = subparser.add_parser("list", description="list tasks")
    list_parser.add_argument(
        "list_type", nargs="?", default=None, choices=["done", "todo", "in_progress"]
    )

    update_parser = subparser.add_parser(
        "update", description="update any task with provided indexing"
    )
    update_parser.add_argument("index", type=int)
    update_parser.add_argument("task", type=str)

    delete_parser = subparser.add_parser("delete", description="delete tasks")
    delete_parser.add_argument("index", type=int)

    mark_in_progress_parser = subparser.add_parser(
        "mark_in_progress", description="mark any task as mark in progress"
    )
    mark_in_progress_parser.add_argument("index", type=int)

    mark_down_parser = subparser.add_parser(
        "mark_done", description="mark any task as done"
    )
    mark_down_parser.add_argument("index", type=int)

    args = parser.parse_args()
    return args


def get_time() -> str:
    time = datetime.datetime.now().strftime("%H : %M - %d/%m/%Y")
    return time


def get_database() -> List:
    try:
        with open(database, "r") as db:
            databse_in_json = json.load(db)
            return databse_in_json
    except json.JSONDecodeError as e:
        print("File Empty")
        return []


def set_database(db: List[Dict]):
    with open(database, "w") as data:
        json.dump(db, data)


def add_a_task(database: List[Dict], args: argparse.Namespace) -> None:
    database.append(
        {
            "id": "".join(random.choice(string.digits) for _ in range(0, 6)),
            "description": args.task,
            "status": "todo",
            "created at": get_time(),
            "updated at": get_time(),
        }
    )


def list_tasks(database: List[Dict], args) -> None:
    data = []
    if args.list_type == None:
        for index, task in enumerate(database):
            task_info_list = list(task.values())
            task_info_list.insert(0, index + 1)
            data.append(task_info_list)

    else:
        match args.list_type:
            case "done":
                for index, task in enumerate(database):
                    task_info_list = []
                    if task["status"] == "done":
                        task_info_list = list(task.values())
                    if len(task_info_list) != 0:
                        task_info_list.insert(0, index + 1)
                    data.append(task_info_list)

            case "in_progress":
                for index, task in enumerate(database):
                    task_info_list = []
                    if task["status"] == "in progress":
                        task_info_list = list(task.values())
                    if len(task_info_list) != 0:
                        task_info_list.insert(0, index + 1)
                    data.append(task_info_list)

            case "todo":
                for index, task in enumerate(database):
                    task_info_list = []
                    if task["status"] == "todo":
                        task_info_list = list(task.values())
                    if len(task_info_list) != 0:
                        task_info_list.insert(0, index + 1)
                    data.append(task_info_list)

    headers = ["Index", "ID", "Description", "Status", "Created At", "Updated At"]
    tabular_format = tabulate.tabulate(data, headers=headers, tablefmt="grid")
    print(tabular_format)
    return None


def update_a_task(database: List[Dict], args: argparse.Namespace) -> None:
    index = int(args.index) - 1
    update_task = args.task
    database[index]["description"] = update_task
    database[index]["updated at"] = get_time()
    return None


def delete_a_task(database: List[Dict], args: argparse.Namespace) -> None:
    index = int(args.index) - 1
    database.pop(index)
    return None


def mark_in_progress_a_task(database: List[Dict], args: argparse.Namespace) -> None:
    index = int(args.index) - 1
    database[index]["status"] = "in progress"
    return None


def mark_done_a_task(database: List[Dict], args: argparse.Namespace) -> None:
    index = int(args.index) - 1
    database[index]["status"] = "done"
    return None


def main():
    args = get_args()
    database = get_database()
    match args.operation:
        case "add":
            add_a_task(database, args)
            set_database(database)
        case "list":
            list_tasks(database, args)
        case "update":
            update_a_task(database, args)
            set_database(database)
        case "delete":
            delete_a_task(database, args)
            set_database(database)
        case "mark_in_progress":
            mark_in_progress_a_task(database, args)
            set_database(database)
        case "mark_done":
            mark_done_a_task(database, args)
            set_database(database)


if __name__ == "__main__":
    main()
