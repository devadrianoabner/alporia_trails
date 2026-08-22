#!/usr/bin/env python3
from src.entity import Entity


class Inventory(Entity):
    def __init__(self, type: type = None,
                 name: str = "Unknown item",
                 entity_type: str = "Unknown type",
                 entity_id: str = None,
                 capacity: int = 0,
                 permission: bool = False,
                 timed: bool = False,
                 time: int = 0) -> None:
        super().__init__(name, entity_type, entity_id)
        self._type = type
        self._capacity = capacity
        self._permission = permission
        self._timed = timed
        self._time = time

    def set_capacity(self, valor: int) -> None:
        self._capacity += valor
