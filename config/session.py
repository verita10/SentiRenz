"""
Session management for storing application-wide session data
"""

import threading
from typing import Any, Dict, Optional


class SessionManager:
    """Manages user session and stores temporary data"""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._session_data: Dict[str, Any] = {}
    
    def set(self, key: str, value: Any) -> None:
        """Set session value"""
        self._session_data[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get session value"""
        return self._session_data.get(key, default)
    
    def exists(self, key: str) -> bool:
        """Check if key exists in session"""
        return key in self._session_data
    
    def delete(self, key: str) -> None:
        """Delete session value"""
        if key in self._session_data:
            del self._session_data[key]
    
    def clear(self) -> None:
        """Clear all session data"""
        self._session_data.clear()
    
    def get_all(self) -> Dict[str, Any]:
        """Get all session data"""
        return self._session_data.copy()


# Singleton instance
session = SessionManager()
