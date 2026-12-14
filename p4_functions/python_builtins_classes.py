import builtins
import inspect

classes = [
    name
    for name in dir(builtins)
    if inspect.isclass(getattr(builtins, name))
]

print(classes[:])
