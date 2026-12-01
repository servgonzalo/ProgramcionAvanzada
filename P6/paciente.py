from functools import reduce
from typing import Callable, Any

def operation_logger(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorador que registra el nombre de la operación, entradas y el resultado."""
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # Identificar nombre de la operación si el primer argumento es una función lambda
        op_name = func.__name__
        if args and callable(args[0]):
            op_name = args[0].__name__ if hasattr(args[0], '__name__') else "lambda_operation"
        
        print(f"\n[LOG] Operación: {op_name} | Argumentos: {args[1:] if len(args) > 1 else args}")
        result = func(*args, **kwargs)
        print(f"[LOG] Resultado: {result}")
        return result
    return wrapper

# Funciones lambda para operaciones matemáticas básicas
add = lambda *args: reduce(lambda x, y: x + y, args)
subtract = lambda a, b: a - b
multiply = lambda a, b: a * b
divide = lambda a, b: a / b if b != 0 else "Error: División por cero"
power = lambda base, exp: base ** exp

@operation_logger
def math_operation(operation: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    """Ejecuta una operación matemática con número arbitrario de argumentos."""
    try:
        return operation(*args, **kwargs)
    except ZeroDivisionError:
        return "Error: División por cero detectada"

if __name__ == "__main__":
    print("=== PRUEBAS EJERCICIO 1 ===")
    math_operation(subtract, 10, 4)
    math_operation(add, 5, 3)
    math_operation(multiply, 2, 6)
    math_operation(divide, 15, 3)
    math_operation(divide, 10, 0)
    math_operation(add, 1, 2, 3, 4, 5)