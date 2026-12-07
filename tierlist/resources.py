"""Module resources."""
__author__ = 'Joan A. Pinol  (japinol)'

import os

import pygame as pg

from tierlist.tools.utils.colors import Color
from tierlist.config import constants as consts
from tierlist.tools.utils import utils_graphics as libg_jp
from tierlist.config.settings import Settings


def file_name_get(name, subname='', folder=consts.BITMAPS_FOLDER):
    return os.path.join(
        folder,
        f"{consts.FILE_NAMES['%s%s' % (name, subname)][0]}"
        f".{consts.FILE_NAMES['%s%s' % (name, subname)][1]}")


class Resource:
    """Some resources used in the app that do not have their own class."""
    clock_click_sound = None
    images = {}
    txt_surfaces = {
        'app_paused': None,
        'press_intro_to_continue_center': None,
        'press_intro_to_continue': None,
        'press_intro_to_continue_2': None,
        }

    @classmethod
    def load_sound_resources(cls):
        file_name = file_name_get(name='snd_clock_click', folder=consts.SOUNDS_FOLDER)
        try:
            cls.clock_click_sound = pg.mixer.Sound(file_name)
        except Exception as e:
            raise Exception(
                f"{e} SDL Error. Probably no sound device found. "
                f"Connect your headphones and it should work")

    @classmethod
    def render_text_frequently_used(cls, app):
        libg_jp.render_text('– Press Escape to Exit  –', Settings.screen_width // 2,
                            (Settings.screen_height // 2.6) - 6,
                            cls.txt_surfaces, 'exit_current_app_confirm', color=Color.CYAN,
                            size=78, align="center")

        libg_jp.render_text('– Press Enter to Continue –', Settings.screen_width // 2,
                            (Settings.screen_height // 1.764) + 82,
                            cls.txt_surfaces, 'press_intro_to_continue_center', color=Color.CYAN,
                            size=82, align="center")

        libg_jp.render_text('– Press Enter to Continue –', Settings.screen_width // 1.992,
                            Settings.screen_height // 1.286,
                            cls.txt_surfaces, 'press_intro_to_continue', color=Color.BLUE,
                            size=68, align="center")
        libg_jp.render_text('– Press Enter to Continue –', Settings.screen_width // 2,
                            Settings.screen_height // 1.290,
                            cls.txt_surfaces, 'press_intro_to_continue_2', color=Color.CYAN,
                            size=68, align="center")

    @classmethod
    def load_and_render_background_images(cls):
        """Load and render background images and effects."""
        img = pg.image.load(file_name_get(folder=consts.BM_BACKGROUNDS_FOLDER,
                                          name='im_background', subname='')).convert()
        img = pg.transform.smoothscale(img, (Settings.screen_width, Settings.screen_height))
        cls.images['background'] = img

        img = pg.image.load(file_name_get(folder=consts.BM_BACKGROUNDS_FOLDER,
                                          name='bg_dark_t1_big_logo', subname='')).convert()
        img = pg.transform.smoothscale(img, (Settings.screen_width, Settings.screen_height))
        cls.images['bg_blue_t1'] = img

        img = pg.image.load(file_name_get(folder=consts.BM_BACKGROUNDS_FOLDER,
                                          name='im_screen_help', subname='')).convert()
        img = pg.transform.smoothscale(img, (Settings.screen_width, Settings.screen_height))
        cls.images['screen_help'] = img

        img = pg.image.load(file_name_get(folder=consts.BM_BACKGROUNDS_FOLDER,
                                          name=Settings.im_bg_start_app)).convert()
        img = pg.transform.smoothscale(img, (Settings.screen_width, Settings.screen_height))
        cls.images['screen_start'] = img

        img = pg.image.load(file_name_get(name='im_simple_tier_list_title')).convert()
        cls.images['im_simple_tier_list_title'] = img

        img = pg.image.load(file_name_get(name='im_help_key')).convert()
        img = pg.transform.smoothscale(
            img,
            (Settings.help_key_size.w,
             Settings.help_key_size.h))
        cls.images['help_key'] = img

        img = pg.image.load(file_name_get(
            folder=consts.BM_LOGOS_FOLDER, name='im_logo_japinol')).convert()
        img = pg.transform.smoothscale(img, (112, 23))
        cls.images['logo_jp'] = img

    @classmethod
    def load_and_render_scorebar_images_and_txt(cls):
        libg_jp.render_text(
            'Selected:',
            Settings.score_pos_score1[0], Settings.screen_bar_near_top + 1,
            cls.txt_surfaces,
            'sb_im_selected_name', color=Color.DARK_BLUE_2)

    @staticmethod
    def load_music_song(current_song):
        pg.mixer.music.load(
            os.path.join(consts.MUSIC_FOLDER, consts.MUSIC_BOX[current_song]))
