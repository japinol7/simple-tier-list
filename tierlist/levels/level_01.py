"""Module level 1."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.levels.level_base import Level


class Level1(Level):

    def __init__(self, id_, app):
        super().__init__(id_, app)
