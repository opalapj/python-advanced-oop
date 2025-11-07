def combiner(a, b, *args, **kwargs):
    print(a, type(a).__name__)
    print(b, type(b).__name__)
    print(args, type(args).__name__)
    print(kwargs, type(kwargs).__name__)


combiner(10, "20", 40, 60, 30, argument1=50, argument2="66")
