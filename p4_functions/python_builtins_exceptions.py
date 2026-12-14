import builtins, inspect

exceptions = [
    name for name in dir(builtins)
    if inspect.isclass(getattr(builtins, name))
    and issubclass(getattr(builtins, name), BaseException)
]

print(exceptions)
