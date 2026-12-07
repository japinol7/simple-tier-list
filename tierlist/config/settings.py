"""Module settings."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.tools.utils import utils
from tierlist.config.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    IM_SIZE,
    IM_ZOOM_SIZE,
    )

FPS_DEFAULT = 64  # Recommended: 64
FPS_MIN = 25
FPS_MAX = 92

FPS_PAUSED = 16
FPS_IN_APP_MENU = 50

DEFAULT_MUSIC_VOLUME = 0.4


class Settings:
    """Settings of the app."""
    screen_width = None
    screen_height = None
    display_start_width = None  # max. width of the user's initial display mode
    display_start_height = None  # max. height of the user's initial display mode
    fps = None
    fps_paused = None
    has_selector_no_light = False
    is_full_screen = False
    im_screen_help = None
    im_bg_start_app = None
    screen_near_top = None
    screen_near_bottom = None
    screen_near_right = None
    screen_bar_near_top = None
    zoom_image_on_right = None
    zoom_image_on_left = None
    font_size1 = None
    font_spc_btn_chars1 = None
    # scores tuple with label and value x positions
    score_pos_door_keys = None
    score_pos_label = None
    score_pos_x = None
    score_pos_score1 = None
    score_pos_level = None
    help_key_size = None
    help_key_pos_factor = None

    @classmethod
    def clean(cls):
        cls.screen_width = SCREEN_WIDTH
        cls.screen_height = SCREEN_HEIGHT
        cls.fps = FPS_DEFAULT
        cls.fps_paused = FPS_PAUSED
        cls.fps_in_app_menu = FPS_IN_APP_MENU
        cls.has_selector_no_light = False
        cls.is_full_screen = False
        cls.im_screen_help = 'im_screen_help'
        cls.im_bg_start_app = 'im_background'
        cls.screen_near_top = None
        cls.screen_near_bottom = None
        cls.screen_near_right = None
        cls.screen_bar_near_top = None
        cls.zoom_image_on_right = None
        cls.zoom_image_on_left = None
        cls.font_size1 = None
        cls.font_spc_btn_chars1 = None
        # scores tuple with label and value x positions
        cls.help_key_pos = 2390, 4
        cls.help_key_size = utils.Size(w=118, h=26)
        cls.score_pos_score1 = [230, 332]
        cls.score_pos_level = [1100, 1175]
        cls.score_pos_label = 15, 70
        cls.score_pos_x = 230

    @classmethod
    def calculate_settings(cls, full_screen=None):
        cls.clean()

        # Set full screen or windowed screen
        cls.is_full_screen = True if full_screen else False

        # Set positions for images and text
        cls.screen_bar_near_top = 6
        cls.zoom_image_on_right = cls.screen_width - IM_ZOOM_SIZE, 43
        cls.zoom_image_on_left = IM_SIZE + 8, 43

        # Font sizes for scores, etc
        cls.font_size1 = 22
        cls.font_spc_btn_chars1 = 15

        cls.screen_near_top = int(cls.screen_height * 0.057)
        cls.screen_near_top = int(cls.screen_near_top * 2)
