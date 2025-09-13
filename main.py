class Todo:
    def __init__(self, title: string=None, is_completed: boolean=None):
        self.title = title
        self.is_completed = is_completed
    def __init__(self, title: string):
        self.title = title
        self.is_completed = False
    def toggle_status(self):
        self.is_completed = not self.is_completed
    def get_title(self) -> string:
        return self.title
    def get_status(self) -> boolean:
        return self.is_completed
    def __str__(self) -> string:
        status_char = "\u2713" if self.is_completed else " "
        return f"[{status_char}] {self.title}"

class TodoList:
    def __init__(self, tasks: list[Todo]=None, todo : contains=None):
        self.tasks = tasks
        self.todo : contains = todo : contains
    def __init__(self):
        self.tasks = []
    def add_task(self, title: string):
        new_todo = Todo(title)
        self.tasks.append(new_todo)
    def remove_task(self, index: int):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
        else:
            raise IndexError("Task index out of bounds.")
    def toggle_task_status(self, index: int):
        if 0 <= index < len(self.tasks):
            self.tasks[index].toggle_status()
        else:
            raise IndexError("Task index out of bounds.")
    def get_all_tasks(self) -> list[Todo]:
        return self.tasks
    def get_task(self, index: int) -> Todo:
        if 0 <= index < len(self.tasks):
            return self.tasks[index]
        else:
            raise IndexError("Task index out of bounds.")
    def is_empty(self) -> boolean:
        return len(self.tasks) == 0
    def get_size(self) -> int:
        return len(self.tasks)

class TodoUI:
    def __init__(self, todo_list: TodoList=None):
        self.todo_list = todo_list
    def __init__(self, todo_list: TodoList):
        self.todo_list = todo_list
    def display_menu(self):
        print("\n--- ToDo Application Menu ---")
        print("1. Create Task")
        print("2. View Tasks")
        print("3. Toggle Task Completion")
        print("4. Remove Task")
        print("5. Exit")
        print("---------------------------")
    def get_user_choice(self) -> int:
        while True:
            try:
                choice = input("Enter your choice (1-5): ")
                if choice.isdigit() and 1 <= int(choice) <= 5:
                    return int(choice)
                else:
                    self.display_error("Invalid choice. Please enter a number between 1 and 5.")
            except EOFError:
                return 5 # Exit on EOF (Ctrl+D)
    def get_task_title_input(self) -> string:
        while True:
            title = input("Enter task title: ").strip()
            if title:
                return title
            self.display_error("Task title cannot be empty.")
    def get_task_index_input(self) -> int:
        while True:
            try:
                index_str = input("Enter task number: ").strip()
                if index_str.isdigit():
                    return int(index_str) - 1 # Convert to 0-based index
                else:
                    self.display_error("Invalid input. Please enter a number.")
            except EOFError:
                return -1 # Indicate cancel or error
    def display_message(self, message: string):
        print(f"\n[INFO] {message}")
    def display_error(self, message: string):
        print(f"\n[ERROR] {message}")
    def display_tasks(self, tasks: list[Todo]):
        if not tasks:
            self.display_message("No tasks to display.")
            return
        print("\n--- Your ToDo List ---")
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")
        print("----------------------")
    def run_application(self):
        while True:
            self.display_tasks(self.todo_list.get_all_tasks())
            self.display_menu()
            choice = self.get_user_choice()
            try:
                if choice == 1:
                    title = self.get_task_title_input()
                    self.todo_list.add_task(title)
                    self.display_message("Task created successfully!")
                elif choice == 2:
                    pass # Tasks are displayed at the start of the loop
                elif choice == 3:
                    if self.todo_list.is_empty():
                        self.display_error("No tasks to toggle.")
                        continue
                    index = self.get_task_index_input()
                    if index == -1: # User cancelled or invalid input
                        continue
                    self.todo_list.toggle_task_status(index)
                    self.display_message("Task status toggled.")
                elif choice == 4:
                    if self.todo_list.is_empty():
                        self.display_error("No tasks to remove.")
                        continue
                    index = self.get_task_index_input()
                    if index == -1: # User cancelled or invalid input
                        continue
                    self.todo_list.remove_task(index)
                    self.display_message("Task removed successfully.")
                elif choice == 5:
                    self.display_message("Exiting application. Goodbye!")
                    break
            except IndexError as e:
                self.display_error(str(e))
            except Exception as e:
                self.display_error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    todo_list = TodoList()
    try:
        todo_ui = TodoUI(todo_list)
    except TypeError:
        todo_ui = TodoUI()
    if hasattr(todo_ui, 'todo_list') and getattr(todo_ui, 'todo_list', None) is None:
        setattr(todo_ui, 'todo_list', todo_list)
    if hasattr(todo_ui, 'start') and callable(getattr(todo_ui, 'start')):
        todo_ui.start()

