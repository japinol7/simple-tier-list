"""Module screen_exit_current_app."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg

from tierlist.resources import Resource
from tierlist.config.settings import Settings
from tierlist.screens.screen_base import ScreenBase


class ScreenExitCurrentApp(ScreenBase):
    """Represents an Exit Current App screen."""

    def __init__(self, app):
        super().__init__(app)

    def _draw(self):
        super()._draw()
        self.app.screen.blit(Resource.images['bg_blue_t1'], (0, 0))
        self.app.screen.blit(
            Resource.images['help_key'],
            (Settings.help_key_pos[0], Settings.help_key_pos[1]))

        self.app.screen.blit(*Resource.txt_surfaces['exit_current_app_confirm'])
        self.app.screen.blit(*Resource.txt_surfaces['press_intro_to_continue_center'])

    def _events_handle(self, events):
        super()._events_handle(events)
        for event in events:
            if (event.type == pg.QUIT
                    or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE)):
                self.app.done = True
                self.done = True

            # KEYDOWN
            elif event.type == pg.KEYDOWN:
                if event.key in (pg.K_KP_ENTER, pg.K_RETURN, pg.K_d):
                    self.done = True

    def _app_loop(self):
        while not self.done:
            events = pg.event.get()
            self._events_handle(events)
            pg.display.flip()
            self.app.clock.tick(Settings.fps_paused)

    def start_up(self, current_time=None, *args, **kwargs):
        super().start_up(current_time=self.app.current_time)

        self._app_loop()

        self.app.is_exit_curr_app_confirm = False
