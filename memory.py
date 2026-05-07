from typing import Dict, Optional, Any
from datetime import datetime
from .models import MemoryState

class CalculatorMemory:
    """Memory management system"""
    
    def __init__(self):
        self._variables: Dict[str, float] = {}
        self._last_result: Optional[float] = None
        self._history: list = []
        
    def store(self, key: str, value: float) -> None:
        """Store value in memory"""
        self._variables[key] = value
        print(f"💾 Stored: {key} = {value}")
        
    def recall(self, key: str) -> Optional[float]:
        """Recall value from memory"""
        value = self._variables.get(key)
        if value is not None:
            print(f"🔍 Recalled: {key} = {value}")
        return value
    
    def clear(self, key: Optional[str] = None) -> None:
        """Clear specific or all memory"""
        if key:
            if key in self._variables:
                del self._variables[key]
                print(f"🗑️ Cleared: {key}")
        else:
            self._variables.clear()
            print("🗑️ Cleared all memory")
    
    def set_last_result(self, value: float) -> None:
        """Store last result"""
        self._last_result = value
        
    def get_last_result(self) -> Optional[float]:
        """Get last result"""
        return self._last_result
    
    def list_all(self) -> Dict[str, float]:
        """List all stored variables"""
        return self._variables.copy()
    
    def get_state(self) -> MemoryState:
        """Get structured memory state"""
        return MemoryState(
            variables=self._variables.copy(),
            last_result=self._last_result,
            timestamp=datetime.now().isoformat(),
            total_variables=len(self._variables)
        )
    
    def has_variable(self, key: str) -> bool:
        """Check if variable exists"""
        return key in self._variables