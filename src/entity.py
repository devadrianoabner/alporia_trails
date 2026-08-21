#!/usr/bin/env python3
import uuid


class Entity():
    def __init__(self, name: str = "Unknown name",
                 entity_type: str = "Unknown type",
                 entity_id: str = None) -> None:
        self._name = name
        self._entity_type = entity_type
        self._id = entity_id if entity_id is not None else str(uuid.uuid4())
