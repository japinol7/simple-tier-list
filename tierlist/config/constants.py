"""Module constants."""
__author__ = 'Joan A. Pinol  (japinol)'

from datetime import datetime
import os
import sys

from tierlist.version import version

APP_NAME_SHORT = 'Simple Tier List'
APP_TECH_NAME = 'tierlist'

N_LEVELS = 1

SCREEN_WIDTH = 2560
SCREEN_HEIGHT = 1440

SCORE_BAR_HEIGHT = 64
IM_SEL_NAME_SHORT_MAX_LEN = 130
IM_NAME_SHORT_LOWER_MAX_LEN = 96
FRAME_IMAGES_MAX = 4600

IM_SIZE = 180
IM_ZOOM_SIZE = 1152

IM_NAME_IN_LIST_SUFFIX_LEN = 6  # Ex: ' --> A'

TIER_ARCHIVED_NAME = 'X - archive'

TIER_NUM_NAMES_MAP = {
    1: 'S',
    2: 'A',
    3: 'B',
    4: 'C',
    5: 'D',
    6: 'E',
    7: TIER_ARCHIVED_NAME,
    }

# 1000 ticks == 1 sec
MIN_TICKS_ALLOWED_TO_PAUSE = 300

# Auto quick save ticks since last quick save
# 60000 * x means x minutes between quick saves
TICKS_AUTO_QUICK_SAVE = 60000 * 3

PAGE_IMAGES_PER_ROW = 12
PAGE_VISIBLE_ROWS = 7

LOG_START_APP_MSG = f"Start app {APP_TECH_NAME} version: {version.get_version()}"
LOG_END_APP_MSG = f"End app {APP_TECH_NAME}"

APP_WEBSITE_URL = "https://github.com/japinol7/simple-tier-list"

LOG_FILE = os.path.join(
    'logs', f"log_{datetime.now().strftime('%Y-%m-%d_%H_%M_%S_%f')}.log")
LOG_FILE_UNIQUE = os.path.join('logs', "log.log")
SYS_STDOUT = sys.stdout

LOG_INPUT_ERROR_PREFIX_MSG = "User input error. "

JSON_INDENT_SIZE = 2

SOUND_FORMAT = 'ogg'
MUSIC_FORMAT = 'ogg'

MSG_ABSOLUTE_Y = 756
MSG_ABSOLUTE_X = 5
MSG_ABSOLUTE_TEXT_LEN = 58
MSG_ABSOLUTE_DURATION = 1  # in secs
MSG_ABSOLUTE_DUR_LONG = 2

MSG_ACTOR_DURATION = 3  # in secs
MSG_ACTOR_DELTA_X = 14
MSG_ACTOR_DELTA_Y = 35

CURRENT_PATH = '.'
BITMAPS_FOLDER = os.path.join(CURRENT_PATH, 'assets', 'img')
SOUNDS_FOLDER = os.path.join(CURRENT_PATH, 'assets', 'snd', SOUND_FORMAT)
MUSIC_FOLDER = os.path.join(CURRENT_PATH, 'assets', 'music')
FONT_DEFAULT_NAME = os.path.join(CURRENT_PATH, 'assets', 'data', 'fonts', 'sans.ttf')
FONT_FIXED_DEFAULT_NAME = os.path.join(
    CURRENT_PATH, 'assets', 'data', 'fonts', 'fixed.ttf')

BM_BACKGROUNDS_FOLDER = os.path.join(BITMAPS_FOLDER, 'backgrounds')
BM_LOGOS_FOLDER = os.path.join(BITMAPS_FOLDER, 'logos')
BM_CLOCKS_FOLDER = os.path.join(BITMAPS_FOLDER, 'clocks')
BM_TEXT_MSGS_FOLDER = os.path.join(BITMAPS_FOLDER, 'text_msgs')
BM_TIERS_FOLDER = os.path.join(BITMAPS_FOLDER, 'tiers')
BM_FRAME_IMAGES_FOLDER = os.path.join(BITMAPS_FOLDER, 'frame_images')
BM_ZOOM_IMAGES_FOLDER = os.path.join(BITMAPS_FOLDER, 'zoom_images')
BM_SELECTORS_FOLDER = os.path.join(BITMAPS_FOLDER, 'selectors')
BM_SPECIAL_EFFECTS_FOLDER = os.path.join(BITMAPS_FOLDER, 'special_effects')
BM_LIGHTS_FOLDER = os.path.join(BM_SPECIAL_EFFECTS_FOLDER, 'lights')

BM_FRAME_IMAGE_NOT_AVAILABLE_FILE = os.path.join(
    BITMAPS_FOLDER, 'frame_images', 'frame_image_not_available.jpg')

MUSIC_BOX = (
    f'tier_list_song__192b.{MUSIC_FORMAT}',
    )

FILE_NAMES = {
    'im_background': ('background', 'png'),
    'im_screen_help': ('screen_help', 'png'),
    'im_logo_japinol': ('logo_japinol_ld', 'png'),
    'im_help_key': ('help_key', 'png'),
    'im_simple_tier_list_title': ('simple_tier_list_title', 'png'),
    'bg_dark_t1_big_logo': ('bg_dark_t1_big_logo', 'png'),
    'im_clocks': ('clock', 'png'),
    'text_msgs': ('text_msg', 'png'),
    'im_tiers': ('tier', 'png'),
    'im_content_tiers': ('content_tier', 'png'),
    'im_images_pool': ('images_pool', 'png'),
    'im_frame_images': ('frame_image', 'png'),
    'im_zoom_images': ('zoom_image', 'png'),
    'im_selectors': ('im_selector', 'png'),
    'im_lights': ('im_light', 'png'),
    'snd_clock_click': ('clock_click', SOUND_FORMAT),
    }

UI_THEMES_FOLDER = os.path.join(CURRENT_PATH, 'assets', 'ui_assets', 'themes')
UI_MAIN_THEME_FILE = os.path.join(UI_THEMES_FOLDER, 'main_theme.json')
UI_X_SPACE_BETWEEN_BUTTONS = 116
UI_Y_SPACE_BETWEEN_BUTTONS = 42

ALLOWED_CHARS_ALPHANUM_DASH = (
        [chr(i) for i in range(65, 91)]
        + [chr(i) for i in range(97, 123)]
        + [chr(i) for i in range(48, 58)]
        + ['_', '-']
    )
ALLOWED_CHARS_ALPHANUM_SPACE = ALLOWED_CHARS_ALPHANUM_DASH + [' ']
