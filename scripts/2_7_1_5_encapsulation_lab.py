class AccountException(Exception):
    pass


class BankAccount:

    def __init__(self, acc_number):
        self.__acc_number = acc_number
        self.__acc_balance = 0
        print(
            "Bank account with number",
            self.__acc_number,
            "created successfully. Current balance:",
            self.__acc_balance,
        )

    @property
    def acc_number(self):
        return self.__acc_number

    @acc_number.setter
    def acc_number(self, number):
        raise AccountException("Change of account number is unavailable.")

    @acc_number.deleter
    def acc_number(self):
        if self.__acc_balance == 0:
            self.__acc_number = None
        else:
            raise AccountException(
                "Delete an account is unavailable as long as the balance is not zero."
            )

    @property
    def acc_balance(self):
        return self.__acc_balance

    @acc_balance.setter
    def acc_balance(self, amount):
        if amount > 100_000:
            print("Deposit is really huge.")
        elif amount < -100_000:
            print("Withdrawal is really huge.")
        if amount < 0:
            raise AccountException(
                "Set a negative balance is unavailable. Current balance: "
                + str(self.__acc_balance)
            )
        else:
            self.__acc_balance = amount


my_account = BankAccount("10 2030 4050")
print(my_account.acc_number, "->", my_account.acc_balance)
my_account.acc_balance = 1_000
print(my_account.acc_number, "->", my_account.acc_balance)
try:
    my_account.acc_balance = -200
except AccountException as e:
    print(e)
print(my_account.acc_number, "->", my_account.acc_balance)
try:
    my_account.acc_number = "10 6070 8090"
except AccountException as e:
    print(e)
print(my_account.acc_number, "->", my_account.acc_balance)
try:
    my_account.acc_balance += 1_000_000
except AccountException as e:
    print(e)
print(my_account.acc_number, "->", my_account.acc_balance)
my_account.acc_balance = 0.01
print(my_account.acc_number, "->", my_account.acc_balance)
try:
    del my_account.acc_number
except AccountException as e:
    print(e)
print(my_account.acc_number, "->", my_account.acc_balance)
