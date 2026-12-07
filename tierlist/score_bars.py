"""Module score_bars."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg

from tierlist.config.constants import SCORE_BAR_HEIGHT
from tierlist.tools.utils.colors import Color
from tierlist.tools.utils import utils_graphics as libg_jp
from tierlist.resources import Resource
from tierlist.config.settings import Settings


class ScoreBar:
    """Represents a score bar."""

    def __init__(self, app):
        self.app = app
        self.user = app.user
        self.level_no = None
        self.level_no_old = None
        self.screen = pg.Surface((Settings.screen_width, SCORE_BAR_HEIGHT))

    def draw_chars_render_text(self, text, x, y, color=Color.YELLOW):
        libg_jp.draw_text_rendered(text, x, y, self.screen, color)

    def render_stats_if_necessary(self, x, y, stats_name):
        # user stats
        libg_jp.draw_text_rendered(
            text=f'{self.user.stats[stats_name]}',
            x=x, y=y, screen=self.screen, color=Color.GRAY45)
        if self.user.stats[stats_name] != self.user.stats_old[stats_name]:
            self.user.stats_old[stats_name] = self.user.stats[stats_name]

    def draw_stats(self):
        # Draw user score titles
        self.screen.blit(*Resource.txt_surfaces['sb_im_selected_name'])

        # Draw score stats and render them if needed
        self.render_stats_if_necessary(
            Settings.score_pos_score1[1],
            Settings.screen_bar_near_top, 'im_selected_name')

    def update(self, level_no, level_no_old):
        if self.app.update_state_counter != 0:
            self.app.screen.blit(self.screen)
            return

        self.level_no = level_no
        self.level_no_old = level_no_old

        self.screen = pg.Surface((Settings.screen_width, SCORE_BAR_HEIGHT))

        self.draw_stats()
        self.screen.set_colorkey(Color.BLACK)
        self.app.screen.blit(self.screen)
