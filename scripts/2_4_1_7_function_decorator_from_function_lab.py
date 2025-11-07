from datetime import datetime
from time import sleep


def decorator(fun):

    def wrapper(*args, **kwargs):
        timestamp = datetime.now()  # get current time using now() method
        string_timestamp = timestamp.strftime(
            "%Y-%m-%d %H:%M:%S"
        )  # convert timestamp to human-readable string
        print("Time of fun execution:", string_timestamp)  # timestamp printing
        fun(*args, **kwargs)

    return wrapper


@decorator
def adding_machine(*args, **kwargs):
    print("Sum of positional arguments:", sum(args))
    print("Sum of keyword arguments:", sum(kwargs.values()))


if __name__ == "__main__":
    adding_machine(1, 2, a=3, b=4)
    sleep(2)
    adding_machine(1, 2)
    sleep(2)
    adding_machine(a=3, b=4)
