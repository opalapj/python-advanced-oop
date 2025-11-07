def container_closure(collective_material):

    def decorator(fun):

        def wrapper(*args, **kwargs):
            fun(*args, **kwargs)
            print("The whole order would be packed with", collective_material)

        return wrapper

    return decorator


def warehouse_closure(material):

    def decorator(fun):

        def wrapper(*args, **kwargs):
            fun(*args, **kwargs)
            print("Wrapping items from {} with {}".format(fun.__name__, material))

        return wrapper

    return decorator


@container_closure("plain cardboard")
@warehouse_closure("bubble foil")
def pack_books(*args, **kwargs):
    print("We'll pack books:", args, kwargs)


if __name__ == "__main__":
    pack_books("Alice in Wonderland", "Winnie the Pooh")
