"""Module user."""
__author__ = 'Joan A. Pinol  (japinol)'

from abc import ABC, abstractmethod

from tierlist.tools.logger.logger import log


class UserBase(ABC):
    users = []

    def __init__(self, name, app):
        self.name = name
        self.app = app
        self.is_alive = True
        self.stats = {}
        self.stats_old = {}

        self.reset_stats()

        self.__class__.users.append(self)
        self.app.is_log_debug and log.debug(f"Create {self}")

    @abstractmethod
    def update(self):
        pass

    def __str__(self):
        return f"User: {self.name}. Class: {self.__class__.__name__}"

    def __repr__(self):
        return f"{self.__class__.__name__}" \
               f"({self.name})"

    def reset_stats(self):
        self.is_alive = True
        self.stats = {
            'im_selected_name': '',
            }
        self.stats_old = {key: None for key in self.stats}

    def die_hard(self):
        self.is_alive = False


class User(UserBase):

    def __init__(self, name, app):
        super().__init__(name, app)

    def update(self):
        super().update()

    @staticmethod
    def get_stats_to_persist(app):
        """Returns a dictionary with all the user's stats to persist."""
        res = {'user': {}}
        pc = app.user
        res['user'] = {
            'im_selected_name': pc.stats['im_selected_name'],
            'sound_effects': app.sound_effects,
            'is_music_paused': app.is_music_paused,
            }
        return res
