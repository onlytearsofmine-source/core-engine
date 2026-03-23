from abc import ABC, abstractmethod
from typing import Dict, List, Optional

class Config:
    def __init__(self, settings: Dict[str, str]):
        self.settings = settings

    @property
    def value(self, key: str) -> str:
        """Get the value for a given key."""
        return self.settings.get(key)

class Logger:
    def __init__(self, name: str, level: str):
        self.name = name
        self.level = level

    def debug(self, message: str):
        print(f"[DEBUG] {self.name} {self.level}: {message}")

    def error(self, message: str):
        print(f"[ERROR] {self.name} {self.level}: {message}")

class Memory:
    def __init__(self):
        self.data = {}

    def get(self, key: str) -> Optional[str]:
        """Get the value for a given key."""
        return self.data.get(key)

    def set(self, key: str, value: str):
        """Set the value for a given key."""
        self.data[key] = value

class MathUtility:
    def add(self, a: int, b: int) -> int:
        return a + b

    def subtract(self, a: int, b: int) -> int:
        return a - b

class Settings:
    def __init__(self):
        self.config = Config({})
        self.logger = Logger('core-engine', 'INFO')
        self.memory = Memory()

    def get_config(self) -> Config:
        return self.config

    def get_logger(self) -> Logger:
        return self.logger

    def get_memory(self) -> Memory:
        return self.memory

class SettingsProxy:
    def __init__(self, settings: Settings):
        self.settings = settings

    def get_config(self) -> Config:
        return self.settings.get_config()

    def get_logger(self) -> Logger:
        return self.settings.get_logger()

    def get_memory(self) -> Memory:
        return self.settings.get_memory()