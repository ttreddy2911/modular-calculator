
from app.operation.operations import Operations
from app.calculation.calculation import Calculation


class CalculationFactory:

    operations_map = {
        "add": Operations.add,
        "subtract": Operations.subtract,
        "multiply": Operations.multiply,
        "divide": Operations.divide,
    }

    @staticmethod
    def create(operation, a, b):

        if operation not in CalculationFactory.operations_map:
            raise ValueError("Invalid operation")

        func = CalculationFactory.operations_map[operation]

        try:
            result = func(a, b)
        except Exception as e:
            raise e

        return Calculation(operation, a, b, result)
