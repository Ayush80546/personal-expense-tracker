from expense import Expense

class ExpenseTracker:
    def __init__(self):
        self._expenses = []

    def add_expense(self, new_expense):
        if not isinstance(new_expense, Expense):
            raise TypeError("passed object must be an instance of Expense")
        self._expenses.append(new_expense)
    def __len__(self):
        return len(self._expenses)