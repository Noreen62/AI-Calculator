import time
import re
from typing import Optional, List, Dict, Any
from datetime import datetime

from .memory import CalculatorMemory
from .operations import MathOperations
from .models import CalculationResult, CalculatorState, MemoryState
from .exceptions import MathError, MemoryError

class CalculatorAgent:
    """Main AI Calculator Agent"""
    
    def __init__(self):
        self.memory = CalculatorMemory()
        self.history: List[CalculationResult] = []
        self.operations = MathOperations()
        
    def evaluate_expression(self, expression: str) -> CalculationResult:
        """Evaluate mathematical expression"""
        start_time = time.time()
        
        try:
            # Preprocess expression
            processed_expr = self._preprocess_expression(expression)
            
            # Prepare safe evaluation environment
            safe_dict = self._get_safe_eval_dict()
            
            # Evaluate
            result = eval(processed_expr, {"__builtins__": {}}, safe_dict)
            result = float(result)
            
            # Store in memory
            self.memory.set_last_result(result)
            
            # Create result object
            calc_result = CalculationResult(
                expression=expression,
                result=result,
                timestamp=datetime.now().isoformat(),
                execution_time_ms=(time.time() - start_time) * 1000
            )
            
            self.history.append(calc_result)
            return calc_result
            
        except Exception as e:
            return CalculationResult(
                expression=expression,
                result=0.0,
                timestamp=datetime.now().isoformat(),
                error=str(e),
                execution_time_ms=(time.time() - start_time) * 1000
            )
    
    def _preprocess_expression(self, expression: str) -> str:
        """Preprocess expression before evaluation"""
        # Replace ANS with last result
        if 'ANS' in expression and self.memory.get_last_result():
            expression = expression.replace('ANS', str(self.memory.get_last_result()))
        
        # Replace stored variables
        for var_name, var_value in self.memory.list_all().items():
            if var_name in expression:
                expression = re.sub(rf'\b{var_name}\b', str(var_value), expression)
        
        # Replace constants
        for const_name, const_value in self.operations.CONSTANTS.items():
            if const_name in expression:
                expression = expression.replace(const_name, str(const_value))
        
        return expression
    
    def _get_safe_eval_dict(self) -> Dict:
        """Get safe dictionary for eval"""
        safe_dict = {}
        
        # Add math functions
        for func_name, func in self.operations.ADVANCED_FUNCS.items():
            safe_dict[func_name] = func
        
        # Add constants
        safe_dict.update(self.operations.CONSTANTS)
        
        return safe_dict
    
    def basic_calc(self, a: float, b: float, operation: str) -> CalculationResult:
        """Perform basic calculation"""
        start_time = time.time()
        expression = f"{a} {operation} {b}"
        
        try:
            result = self.operations.basic_operation(a, b, operation)
            self.memory.set_last_result(result)
            
            calc_result = CalculationResult(
                expression=expression,
                result=result,
                timestamp=datetime.now().isoformat(),
                execution_time_ms=(time.time() - start_time) * 1000
            )
            
            self.history.append(calc_result)
            return calc_result
            
        except MathError as e:
            return CalculationResult(
                expression=expression,
                result=0.0,
                timestamp=datetime.now().isoformat(),
                error=str(e),
                execution_time_ms=(time.time() - start_time) * 1000
            )
    
    def advanced_calc(self, func_name: str, value: float) -> CalculationResult:
        """Perform advanced calculation"""
        start_time = time.time()
        expression = f"{func_name}({value})"
        
        try:
            result = self.operations.advanced_function(func_name, value)
            self.memory.set_last_result(result)
            
            calc_result = CalculationResult(
                expression=expression,
                result=result,
                timestamp=datetime.now().isoformat(),
                execution_time_ms=(time.time() - start_time) * 1000
            )
            
            self.history.append(calc_result)
            return calc_result
            
        except MathError as e:
            return CalculationResult(
                expression=expression,
                result=0.0,
                timestamp=datetime.now().isoformat(),
                error=str(e),
                execution_time_ms=(time.time() - start_time) * 1000
            )
    
    def memory_store(self, key: str, value: float) -> None:
        """Store value in memory"""
        self.memory.store(key, value)
    
    def memory_recall(self, key: str) -> Optional[float]:
        """Recall value from memory"""
        return self.memory.recall(key)
    
    def memory_clear(self, key: Optional[str] = None) -> None:
        """Clear memory"""
        self.memory.clear(key)
    
    def memory_list(self) -> Dict[str, float]:
        """List all memory variables"""
        return self.memory.list_all()
    
    def get_history(self, limit: Optional[int] = None) -> List[Dict]:
        """Get calculation history"""
        history_list = [r.to_dict() for r in self.history if not r.error]
        if limit:
            return history_list[-limit:]
        return history_list
    
    def get_state(self) -> CalculatorState:
        """Get complete calculator state"""
        return CalculatorState(
            memory=self.memory.get_state(),
            history=self.history[-10:],  # Last 10 calculations
            timestamp=datetime.now().isoformat()
        )
    
    def clear_history(self) -> None:
        """Clear history"""
        self.history.clear()
    
    def reset(self) -> None:
        """Reset calculator"""
        self.memory.clear()
        self.history.clear()
    
    def get_available_operations(self) -> Dict:
        """Get list of available operations"""
        return self.operations.list_operations()