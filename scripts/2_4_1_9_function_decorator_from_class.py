class WarehouseDecorator:
    def __init__(self, material):
        self.material = material

    def __call__(self, fun):
        def internal_wrapper(*args, **kwargs):
            print("Wrapping items from {} with {}".format(fun.__name__, self.material))
            fun(*args, **kwargs)

        return internal_wrapper


@WarehouseDecorator("kraft")
def pack_books(*args, **kwargs):
    print("We'll pack books:", args, kwargs)


if __name__ == "__main__":
    pack_books("Alice in Wonderland", "Winnie the Pooh", a="Kapitan Bomba")
