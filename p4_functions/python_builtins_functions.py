import builtins
import types

functions = [
    name 
    for name in dir(builtins) 
    if isinstance(getattr(builtins, name), types.BuiltinFunctionType) and not name.startswith('__')
]

print(sorted(functions))

# Списъкът е непълен. Изпуснати са някои функции, които връщат инстанция на даден клас.
# Без системните функции '__build_class__', '__import__'
