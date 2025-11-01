from abc import ABC, abstractmethod
from loguru import logger
from typing import Any, Dict


class BaseAgent(ABC):
    """Base class for all agents"""
    
    def __init__(self, name: str):
        self.name = name
        self.enabled = True
        logger.info(f"Agent initialized: {name}")
    
    @abstractmethod
    def execute(self, data: Dict[str, Any]) -> bool:
        """
        Execute the agent's action
        
        Args:
            data: Data required for the action
        
        Returns:
            True if successful, False otherwise
        """
        pass
    
    def enable(self):
        """Enable the agent"""
        self.enabled = True
        logger.info(f"Agent enabled: {self.name}")
    
    def disable(self):
        """Disable the agent"""
        self.enabled = False
        logger.info(f"Agent disabled: {self.name}")
    
    def is_enabled(self) -> bool:
        """Check if agent is enabled"""
        return self.enabled

