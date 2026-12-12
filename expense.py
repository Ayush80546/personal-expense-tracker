class InvalidAmountError(Exception):
    """
    Raised when an Expense amount is not greater than zero.
    """
    pass
class Expense:
    """
    Represents an Expense with category, amount and description.
    """
    def __init__(self, category, amount, description):
        """
        default constructor which creates Expense object
        """
        self.category = category
        self.amount = amount
        self.description = description

    def __str__(self):
        return f"{self.category} | {self.amount} | {self.description}"

    def __repr__(self):
        return f"Expense(category={self.category!r}, amount={self.amount!r}, description={self.description!r})"

    @property
    def category(self):
        return self._category
    @category.setter
    def category(self, new_category):
        if not new_category.strip():
            raise ValueError("Category cannot be empty")
        self._category = new_category
    @property
    def amount(self):
        return self._amount
    @amount.setter
    def amount(self, new_amount):
        new_amount = float(new_amount)
        if new_amount <=0.0:
            raise InvalidAmountError("Amount must be greater than zero.")
        self._amount = new_amount
    @property
    def description(self):
        return self._description
    @description.setter
    def description(self, new_description):
        if not new_description.strip():
            raise ValueError("Description cannot be empty")
        self._description = new_description
    @classmethod
    def from_string(cls, line):
        """
        alternative constructor to create special class object from a line of string 
        """
        category, amount, description = line.strip().split("|")
        return cls(category, amount, description)
