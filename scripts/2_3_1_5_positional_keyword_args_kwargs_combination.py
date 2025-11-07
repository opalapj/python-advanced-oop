def combiner(a, b, *args, e=5, f=6, **kwargs):
    print("Defined positional args:", a, b)
    print("Additional positional args:", args)
    print("Defined keyword args:", e, f)
    print("Additional keyword args:", kwargs)
    super_combiner(args, kwargs)  # args and kwargs are normal variables in this space.
    super_combiner(
        *args, **kwargs
    )  # Argument after * must be a tuple, argument after ** must be a mapping (here: dictionary).
    # super_combiner(*kwargs, **args)  # Erroneous (opposite to the above case).


def super_combiner(*f_args, **f_kwargs):
    print("Forwarded positional args:", f_args)
    print("Forwarded keyword args:", f_kwargs)
    return


combiner(1, 2, 3, 4, e=15, f=16, g=7, h=8)
