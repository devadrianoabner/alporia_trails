#!/usr/bin/env python3


class Entity():
    def __init__(self, name: str = "Unknown name",
                 location: tuple = (0, 0, 0),
                 type: str = "Unknown type",
                 id: any = id()) -> None:
        self._name = name
        self._location = location
        self._type = type
        self._id = id
