
class Calculation:

    history = []

    def __init__(self, operation, a, b, result):
        self.operation = operation
        self.a = a
        self.b = b
        self.result = result

        Calculation.history.append(self)

    def __repr__(self):
        return f"{self.a} {self.operation} {self.b} = {self.result}"

    @classmethod
    def get_history(cls):
        return cls.history
