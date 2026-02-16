
from app.calculation.factory import CalculationFactory
from app.calculation.calculation import Calculation


def start():

    print("Professional CLI Calculator")
    print("Type 'help' for commands")

    while True:

        command = input("\nEnter operation: ").lower()

        if command == "exit":
            print("Goodbye!")
            break

        elif command == "help":
            print("""
Available commands:
add, subtract, multiply, divide
history -> show calculations
exit -> quit program
            """)

        elif command == "history":
            for calc in Calculation.get_history():
                print(calc)

        else:
            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                calc = CalculationFactory.create(command, a, b)

                print("Result:", calc.result)

            except ValueError as e:
                print("Error:", e)

            except Exception:
                print("Invalid input. Try again.")  # pragma: no cover
