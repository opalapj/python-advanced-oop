def closure(material):

    def decorator(fun):

        def internal_wrapper(*args, **kwargs):
            print("Wrapping items from {} with {}".format(fun.__name__, material))
            fun(*args, **kwargs)

        return internal_wrapper

    return decorator


@closure("kraft")
def pack_books(*args, **kwargs):
    print("We'll pack books:", args, kwargs)


if __name__ == "__main__":
    pack_books("Alice in Wonderland", "Winnie the Pooh")
