#!/usr/bin/env python3
from src.entity import Entity


class Character(Entity):
    def __init__(self,
                 name: str = "Unknown character",
                 entity_type: str = "Unknown type",
                 entity_id: str = None,
                 seed: dict = (None, None),
                 attributes: dict = (None, None)) -> None:
        super().__init__(name, entity_type, entity_id)
        self._seed = seed
        self._attributes = attributes
