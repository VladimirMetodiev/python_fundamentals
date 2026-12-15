import builtins

functions = [
    name for name in dir(builtins)
    if callable(getattr(builtins, name))
    and not name.startswith('__')
    and not (isinstance(getattr(builtins, name), type) and issubclass(getattr(builtins, name), BaseException))
]

print(sorted(functions))
