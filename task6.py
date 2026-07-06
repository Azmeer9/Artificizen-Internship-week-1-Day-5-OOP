def perform_calculation(value1, value2):
    try:
        first_number = int(value1)
        second_number = int(value2)

        answer = first_number / second_number

        with open("data.txt", "r") as file:
            file.read()

    except ValueError:
        print("Invalid input! Please enter numeric values only.")

    except ZeroDivisionError:
        print("Division by zero is not allowed.")

    except FileNotFoundError:
        print("Requested file could not be found.")

    else:
        print(f"Calculated Result: {answer}")

    finally:
        print("Program execution completed.")


def run_examples():
    perform_calculation("25", "5")
    print("----------------")

    perform_calculation("18", "0")
    print("----------------")

    perform_calculation("xyz", "4")


if __name__ == "__main__":
    run_examples()