import math
from typing import Dict, Callable, Any
from .exceptions import MathError

class MathOperations:
    """Mathematical operations handler"""
    
    # Basic operations
    BASIC_OPS: Dict[str, Callable] = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else float('inf'),
        '^': lambda x, y: x ** y,
        '%': lambda x, y: x % y,
        '//': lambda x, y: x // y,
    }
    
    # Advanced functions
    ADVANCED_FUNCS: Dict[str, Callable] = {
        'sqrt': math.sqrt,
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'asin': math.asin,
        'acos': math.acos,
        'atan': math.atan,
        'log': math.log10,
        'ln': math.log,
        'log2': math.log2,
        'exp': math.exp,
        'abs': abs,
        'floor': math.floor,
        'ceil': math.ceil,
        'factorial': math.factorial,
        'degrees': math.degrees,
        'radians': math.radians,
        'sinh': math.sinh,
        'cosh': math.cosh,
        'tanh': math.tanh,
    }
    
    # Constants
    CONSTANTS = {
        'pi': math.pi,
        'e': math.e,
        'tau': math.tau,
        'inf': math.inf,
        'phi': (1 + math.sqrt(5)) / 2,  # Golden ratio
    }
    
    @classmethod
    def basic_operation(cls, a: float, b: float, operation: str) -> float:
        """Perform basic operation"""
        if operation not in cls.BASIC_OPS:
            raise MathError(f"Unknown operation: {operation}")
        
        try:
            result = cls.BASIC_OPS[operation](a, b)
            return result
        except Exception as e:
            raise MathError(f"Operation failed: {str(e)}")
    
    @classmethod
    def advanced_function(cls, func_name: str, value: float) -> float:
        """Perform advanced function"""
        if func_name not in cls.ADVANCED_FUNCS:
            raise MathError(f"Unknown function: {func_name}")
        
        try:
            result = cls.ADVANCED_FUNCS[func_name](value)
            return result
        except Exception as e:
            raise MathError(f"Function failed: {str(e)}")
    
    @classmethod
    def get_constant(cls, name: str) -> float:
        """Get mathematical constant"""
        if name not in cls.CONSTANTS:
            raise MathError(f"Unknown constant: {name}")
        return cls.CONSTANTS[name]
    
    @classmethod
    def list_operations(cls) -> Dict:
        """List all available operations"""
        return {
            "basic": list(cls.BASIC_OPS.keys()),
            "advanced": list(cls.ADVANCED_FUNCS.keys()),
            "constants": list(cls.CONSTANTS.keys())
        }