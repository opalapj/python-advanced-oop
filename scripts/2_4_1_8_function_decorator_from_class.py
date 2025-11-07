class SimpleDecorator:
    def __init__(self, fun):
        self.fun = fun

    def __call__(self, *args, **kwargs):
        print('"{}" was called with the following arguments'.format(self.fun.__name__))
        print("\t{}\n\t{}\n".format(args, kwargs))
        self.fun(*args, **kwargs)
        print("Decorator is still operating")


@SimpleDecorator
def combiner(*args, **kwargs):
    print("\tHello from the decorated function; received arguments:", args, kwargs)


if __name__ == "__main__":
    combiner("a", "b", exec="yes")
