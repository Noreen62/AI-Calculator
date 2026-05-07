from dataclasses import dataclass, asdict
from typing import Optional, Dict, List, Any
from datetime import datetime
import json

@dataclass
class CalculationResult:
    """Structured output for calculation results"""
    expression: str
    result: float
    timestamp: str
    memory_used: Optional[str] = None
    error: Optional[str] = None
    execution_time_ms: Optional[float] = None
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)
    
    def __str__(self) -> str:
        if self.error:
            return f"❌ Error: {self.error}"
        return f"✅ {self.expression} = {self.result}"

@dataclass
class MemoryState:
    """Structured output for memory state"""
    variables: Dict[str, float]
    last_result: Optional[float]
    timestamp: str
    total_variables: int
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

@dataclass
class CalculatorState:
    """Complete calculator state"""
    memory: MemoryState
    history: List[CalculationResult]
    timestamp: str
    version: str = "1.0.0"
    
    def to_dict(self) -> Dict:
        return {
            "memory": self.memory.to_dict(),
            "history": [h.to_dict() for h in self.history],
            "timestamp": self.timestamp,
            "version": self.version
        }
    
    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)