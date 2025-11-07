def decorator(fun):

    def wrapper(*args, **kwargs):
        print('"{}" was called with the following arguments'.format(fun.__name__))
        print("\t{}\n\t{}".format(args, kwargs))
        fun(*args, **kwargs)
        print("Decorator is still operating")

    return wrapper


@decorator
def simple_fun(*args, **kwargs):
    print("\tHello from the decorated function; received arguments:", args, kwargs)


if __name__ == "__main__":
    simple_fun("a", "b", exec="yes")
