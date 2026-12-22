"""Module screen_help."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg

from tierlist.resources import Resource
from tierlist.config.settings import Settings
from tierlist.screens.screen_base import ScreenBase


class ScreenHelp(ScreenBase):
    """Represents a help screen."""

    def __init__(self, app):
        super().__init__(app)

    def _draw(self):
        super()._draw()
        self.app.screen.blit(Resource.images['bg_blue_t1'], (0, 0))
        self.app.screen.blit(Resource.images['screen_help'],
            (Settings.screen_width // 2 - Resource.images['screen_help'].get_width() // 2,
            Settings.screen_height // 2 - Resource.images['screen_help'].get_height() // 2))

    def _events_handle(self, events):
        super()._events_handle(events)
        for event in events:
            if event.type == pg.QUIT \
                    or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                if self.app.is_start_screen:
                    self.done = True
                else:
                    self.app.is_exit_app = True
                    self.app.is_exit_curr_app_confirm = True
                    self.done = True

            # KEYDOWN
            elif event.type == pg.KEYDOWN:
                if event.key in (pg.K_F1, pg.K_KP_ENTER, pg.K_RETURN):
                    self.done = True

    def _app_loop(self):
        clock = pg.time.Clock()
        while not self.done:
            events = pg.event.get()
            self._events_handle(events)
            pg.display.flip()
            clock.tick(Settings.fps_paused)

    def start_up(self, current_time=None, *args, **kwargs):
        super().start_up(current_time=self.app.current_time)

        self._app_loop()

        self.app.is_help_screen = False
