#!/usr/bin/env python3


class Character(Entity):
    def __init__(self, seed: dict,
                 attributes: dict) -> None:
        self._seed = seed
        self._attributes = attributes
