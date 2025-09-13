import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoList, TodoUI

class TestTodo(unittest.TestCase):
    def test_todo_creation_with_title(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")
        self.assertFalse(todo.is_completed)

    def test_todo_creation_with_title_and_status(self):
        todo = Todo("Walk the dog", True)
        self.assertEqual(todo.title, "Walk the dog")
        self.assertTrue(todo.is_completed)

    def test_toggle_status(self):
        todo = Todo("Pay bills")
        todo.toggle_status()
        self.assertTrue(todo.is_completed)
        todo.toggle_status()
        self.assertFalse(todo.is_completed)

    def test_get_title(self):
        todo = Todo("Clean the house")
        self.assertEqual(todo.get_title(), "Clean the house")

    def test_get_status(self):
        todo = Todo("Do laundry")
        self.assertFalse(todo.get_status())
        todo.toggle_status()
        self.assertTrue(todo.get_status())

    def test_str_representation(self):
        todo = Todo("Write report", True)
        self.assertEqual(str(todo), "[\u2713] Write report")
        todo = Todo("Read a book")
        self.assertEqual(str(todo), "[ ] Read a book")

class TestTodoList(unittest.TestCase):
    def setUp(self):
        self.todo_list = TodoList()

    def test_add_task(self):
        self.todo_list.add_task("Grocery Shopping")
        self.assertEqual(self.todo_list.get_size(), 1)
        self.assertEqual(self.todo_list.get_task(0).get_title(), "Grocery Shopping")

    def test_remove_task(self):
        self.todo_list.add_task("Grocery Shopping")
        self.todo_list.remove_task(0)
        self.assertTrue(self.todo_list.is_empty())

    def test_remove_task_index_error(self):
        with self.assertRaises(IndexError):
            self.todo_list.remove_task(0)

    def test_toggle_task_status(self):
        self.todo_list.add_task("Grocery Shopping")
        self.todo_list.toggle_task_status(0)
        self.assertTrue(self.todo_list.get_task(0).get_status())
        self.todo_list.toggle_task_status(0)
        self.assertFalse(self.todo_list.get_task(0).get_status())

    def test_toggle_task_status_index_error(self):
        with self.assertRaises(IndexError):
            self.todo_list.toggle_task_status(0)

    def test_get_all_tasks(self):
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        tasks = self.todo_list.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].get_title(), "Task 1")
        self.assertEqual(tasks[1].get_title(), "Task 2")

    def test_get_task(self):
        self.todo_list.add_task("Task 1")
        task = self.todo_list.get_task(0)
        self.assertEqual(task.get_title(), "Task 1")

    def test_get_task_index_error(self):
        with self.assertRaises(IndexError):
            self.todo_list.get_task(0)

    def test_is_empty(self):
        self.assertTrue(self.todo_list.is_empty())
        self.todo_list.add_task("Task 1")
        self.assertFalse(self.todo_list.is_empty())

    def test_get_size(self):
        self.assertEqual(self.todo_list.get_size(), 0)
        self.todo_list.add_task("Task 1")
        self.assertEqual(self.todo_list.get_size(), 1)

class TestTodoUI(unittest.TestCase):
    def setUp(self):
        self.todo_list = TodoList()
        self.todo_ui = TodoUI(self.todo_list)

    @patch('builtins.input', return_value='1')
    def test_get_user_choice_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_user_choice(), 1)

    @patch('builtins.input', side_effect=['a', '7', '3'])
    def test_get_user_choice_invalid_then_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_user_choice(), 3)

    @patch('builtins.input', return_value='')
    def test_get_task_title_input_empty(self, mock_input):
        with patch('main.TodoUI.display_error') as mock_display_error:
            mock_input.side_effect = ['', 'Valid Title']
            self.assertEqual(self.todo_ui.get_task_title_input(), 'Valid Title')
            mock_display_error.assert_called_once()

    @patch('builtins.input', return_value='Task Title')
    def test_get_task_title_input_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_task_title_input(), 'Task Title')

    @patch('builtins.input', return_value='2')
    def test_get_task_index_input_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_task_index_input(), 1)

    @patch('builtins.input', side_effect=['a', '2'])
    def test_get_task_index_input_invalid_then_valid(self, mock_input):
        with patch('main.TodoUI.display_error') as mock_display_error:
            self.assertEqual(self.todo_ui.get_task_index_input(), 1)
            mock_display_error.assert_called_once()

    @patch('builtins.print')
    def test_display_message(self, mock_print):
        self.todo_ui.display_message("Test message")
        mock_print.assert_called_with("\n[INFO] Test message")

    @patch('builtins.print')
    def test_display_error(self, mock_print):
        self.todo_ui.display_error("Test error")
        mock_print.assert_called_with("\n[ERROR] Test error")

    @patch('builtins.print')
    def test_display_tasks_empty(self, mock_print):
        with patch('main.TodoUI.display_message') as mock_display_message:
            self.todo_ui.display_tasks([])
            mock_display_message.assert_called_with("No tasks to display.")

    @patch('builtins.print')
    def test_display_tasks_non_empty(self, mock_print):
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        with patch('main.TodoUI.display_message') as mock_display_message:
             self.todo_ui.display_tasks(self.todo_list.get_all_tasks())
        mock_print.assert_called()
        # No need to check print values, as we're using UI display. Just check that it was called.
    
    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_create_task(self, mock_input, mock_print):
        mock_input.side_effect = ['1', 'New Task', '5']
        with patch('main.TodoUI.display_message') as mock_display_message:
            self.todo_ui.run_application()
            self.assertEqual(self.todo_list.get_size(), 1)
            self.assertEqual(self.todo_list.get_task(0).get_title(), "New Task")
            mock_display_message.assert_called_with("Task created successfully!")

    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_toggle_task_status(self, mock_input, mock_print):
        self.todo_list.add_task("Task 1")
        mock_input.side_effect = ['3', '1', '5']
        with patch('main.TodoUI.display_message') as mock_display_message:
            self.todo_ui.run_application()
            self.assertTrue(self.todo_list.get_task(0).get_status())
            mock_display_message.assert_called_with("Task status toggled.")

    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_remove_task(self, mock_input, mock_print):
        self.todo_list.add_task("Task 1")
        mock_input.side_effect = ['4', '1', '5']
        with patch('main.TodoUI.display_message') as mock_display_message:
            self.todo_ui.run_application()
            self.assertTrue(self.todo_list.is_empty())
            mock_display_message.assert_called_with("Task removed successfully.")

    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_exit(self, mock_input, mock_print):
        mock_input.return_value = '5'
        with patch('main.TodoUI.display_message') as mock_display_message:
            self.todo_ui.run_application()
            mock_display_message.assert_called_with("Exiting application. Goodbye!")
    
    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_index_error(self, mock_input, mock_print):
        self.todo_list.add_task("Task 1")
        mock_input.side_effect = ['3', '2', '5'] # Try to toggle index 2, which doesn't exist
        with patch('main.TodoUI.display_error') as mock_display_error:
            self.todo_ui.run_application()
            mock_display_error.assert_called() # Check error message was called.

    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_empty_list_toggle(self, mock_input, mock_print):
        mock_input.return_value = '3' # Select toggle
        with patch('main.TodoUI.display_error') as mock_display_error:
            self.todo_ui.run_application()
            mock_display_error.assert_called_with("No tasks to toggle.")

    @patch('builtins.print')
    @patch('builtins.input')
    def test_run_application_empty_list_remove(self, mock_input, mock_print):
        mock_input.return_value = '4' # Select Remove
        with patch('main.TodoUI.display_error') as mock_display_error:
            self.todo_ui.run_application()
            mock_display_error.assert_called_with("No tasks to remove.")