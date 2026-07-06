class LowFundsError(Exception):
    pass


class Account:
    def __init__(self, account_holder, opening_balance=0):
        self.account_holder = account_holder
        self.current_balance = opening_balance

    def add_money(self, value):
        if value <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.current_balance += value

    def take_money(self, value):
        if value <= 0:
            raise ValueError("Enter a valid withdrawal amount.")

        if value > self.current_balance:
            raise LowFundsError(
                f"Requested {value}, but only {self.current_balance} is available."
            )

        self.current_balance -= value


def display_balance(user_account):
    print(f"Current Balance: {user_account.current_balance}")


if __name__ == "__main__":
    user = Account("Azmeer", opening_balance=700)

    user.add_money(200)
    print("After Deposit:")
    display_balance(user)

    try:
        user.take_money(10000)
    except LowFundsError as error:
        print(f"Transaction Error: {error}")

    user.take_money(300)
    print("After Withdrawal:")
    display_balance(user)