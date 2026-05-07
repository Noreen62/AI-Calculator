class CalculatorError(Exception):
    """Base calculator exception"""
    pass

class MathError(CalculatorError):
    """Math operation error"""
    pass

class MemoryError(CalculatorError):
    """Memory operation error"""
    pass

class ValidationError(CalculatorError):
    """Input validation error"""
    pass