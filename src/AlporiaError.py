#!usr/bin/env python3


class AlporiaError(Exception):
    def __init__(self, message="Unknown alporia error") -> None:
        super()._init__(message)
