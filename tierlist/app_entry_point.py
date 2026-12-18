"""Module app_entry_point."""
__author__ = 'Joan A. Pinol  (japinol)'
__all__ = ['App']

import pygame as pg

from tierlist.models.actors.user import User

from tierlist.config.constants import (
    FONT_DEFAULT_NAME, FONT_FIXED_DEFAULT_NAME,
    MIN_TICKS_ALLOWED_TO_PAUSE,
    TICKS_AUTO_QUICK_SAVE,
    )
from tierlist.help_info import DebugInfo, HelpInfo
from tierlist.tools.utils import utils_graphics as libg_jp
from tierlist.resources import Resource
from tierlist.score_bars import ScoreBar
from tierlist import screens
from tierlist.config.settings import Settings, DEFAULT_MUSIC_VOLUME
from tierlist import levels
from tierlist.levels import Level
from tierlist.models.actors.items.zoom_images import ZoomImage
from tierlist.models.actors.text_msgs import TextMsg
from tierlist.models.sprite_selectors import SelectorA
from tierlist.handle_sprite_selector import (
    handle_sprite_selector,
    handle_zoom_selected_sprite,
    )
from tierlist.navigate_isolated_content import navigate_isolated_content
from tierlist.persistence.persistence_settings import (
    PERSISTENCE_PATH_DEFAULT,
    PersistenceSettings,
    )
from tierlist.persistence.persistence_utils import (
    create_persistence_dirs_if_necessary,
    )
from tierlist.persistence import persistence
from tierlist.ui.ui_manager.ui_manager import UIManager
from tierlist.tools.logger.logger import log


class App:
    """Represents a 'Simple Tier List' program."""
    is_exit_app = False
    is_first_app = True
    is_log_debug = False
    current_app = 0
    current_time = None
    size = None
    screen = None
    screen_flags = None
    normal_screen_flags = None
    full_screen_flags = None
    no_log_datetime = False
    stdout_log = False
    ui_manager = None
    new_app = False
    is_load_last_app_failed = False

    def __init__(self, is_debug=None, is_full_screen=False,
                 no_log_datetime=None, stdout_log=None,
                 is_no_display_scaled=None):
        self.name = "Simple Tier List"
        self.name_short = "Simple Tier List"
        self.start_time = None
        self.quick_save_time = None
        self.done = None
        self.user = None
        self.is_debug = is_debug
        self.is_paused = False
        self.pause_action = None
        self.is_start_screen = True
        self.is_full_screen_switch = False
        self.is_help_screen = False
        self.is_exit_curr_app_confirm = False
        self.is_music_paused = True
        self.sound_effects = False
        self.show_fps = False
        self.current_position = False
        self.persistence_path = PERSISTENCE_PATH_DEFAULT
        self.persistence_path_from_user = ''
        self.levels = []
        self.levels_qty = 0
        self.level = None
        self.level_no = 0
        self.level_no_old = None
        self.clock = False
        self.clock_sprites = None
        self.selector_sprites = None
        self.selector_sprite = None
        self.is_selector_visible = True
        self.text_msg_sprites = None
        self.score_bars = None
        self.help_info = None
        self.debug_info = None
        self.current_song = 0
        self.screen_start_app = None
        self.screen_exit_current_app = None
        self.screen_pause = None
        self.screen_help = None
        self.selected_image = None
        self.selected_im_content = None
        self.sel_im_content_page = 0
        self.zoom_image = None
        self.images_pool = None
        self.mouse_pos = 0, 0
        self.is_continue_app = False
        self.is_load_user_app = False
        self.can_user_leave_app = True

        App.is_exit_app = False
        if App.current_app > 0:
            App.is_first_app = False

        if App.is_first_app:
            self._first_app_setup(
                no_log_datetime, stdout_log, is_full_screen,
                is_no_display_scaled)
        else:
            self.user = User.users[0]
            self.user.reset_stats()

        self.current_time_delta = pg.time.get_ticks() / 1000.0

        # Initialize screens
        self.screen_exit_current_app = screens.ScreenExitCurrentApp(self)
        self.screen_help = screens.ScreenHelp(self)
        self.screen_pause = screens.ScreenPause(self)

    def _first_app_setup(
            self, no_log_datetime, stdout_log,
            is_full_screen, is_no_display_scaled=None
        ):
        App.no_log_datetime = no_log_datetime
        App.stdout_log = stdout_log

        # Calculate settings
        pg_display_info = pg.display.Info()
        Settings.display_start_width = pg_display_info.current_w
        Settings.display_start_height = pg_display_info.current_h
        Settings.calculate_settings(full_screen=is_full_screen)

        # Set screen to the settings configuration
        App.size = Settings.screen_width, Settings.screen_height
        App.full_screen_flags = pg.FULLSCREEN \
            if is_no_display_scaled else pg.FULLSCREEN | pg.SCALED
        App.normal_screen_flags = pg.SHOWN \
            if is_no_display_scaled else pg.SHOWN | pg.SCALED
        App.screen_flags = App.full_screen_flags \
            if Settings.is_full_screen else App.normal_screen_flags
        App.screen = pg.display.set_mode(App.size, App.screen_flags)

        # Load and render resources
        Resource.load_and_render_background_images()
        Resource.load_and_render_scorebar_images_and_txt()
        Resource.load_sound_resources()
        Resource.load_music_song(self.current_song)

        # Render characters in some colors to use it as a cache
        libg_jp.chars_render_text_tuple(font_name=FONT_DEFAULT_NAME)
        libg_jp.chars_render_text_tuple(font_name=FONT_FIXED_DEFAULT_NAME)

        # Initialize music
        pg.mixer.music.set_volume(DEFAULT_MUSIC_VOLUME)
        pg.mixer.music.play(loops=-1)
        if self.is_music_paused:
            pg.mixer.music.pause()

        # Initialize persistence settings if necessary
        PersistenceSettings.init_settings(self.persistence_path)

        # Initialize UI
        App.ui_manager = UIManager(self)

        self.user = User("User 1", app=self)

    @staticmethod
    def set_is_exit_app(is_exit_app):
        App.is_exit_app = is_exit_app

    def clean_app_data(self):
        self.__class__.ui_manager.clean_app_data()
        Level.clean_data(self)
        self.__class__.ui_manager.clean_app_data()

        # Activate GUI elements
        self.screen_pause.ui_in_app \
            .set_items_active_state_based_on_im_content(True)

    def restore_selected_image_last_tier_if_needed(self):
        self.is_selector_visible = True
        selected_image = self.selected_image

        if not (selected_image and selected_image.previous_tier):
            return

        if self.selected_im_content \
                and self.selected_im_content != selected_image.previous_tier:
            self.level.frame_images.remove(selected_image)

        selected_image.previous_tier.insert_content_image(
            selected_image.previous_pos_index, selected_image)

        self.selected_image = None
        self.user.stats['im_selected_name'] = ''

        if self.level.zoom_images:
            self.level.zoom_images.empty()

    def exit_app_session_actions(self):
        self.restore_selected_image_last_tier_if_needed()
        persistence.persist_app_data(self)
        self.clean_app_data()

    def put_initial_actors_on_the_board(self):
        self.clock_sprites = pg.sprite.Group()
        self.selector_sprites = pg.sprite.Group()
        self.text_msg_sprites = pg.sprite.Group()

        # Initialize levels
        self.levels = Level.factory(levels_module=levels, app=self)
        self.levels_qty = len(self.levels)
        self.level_no = 0
        self.level = self.user.level = self.levels[self.level_no]

        self.is_log_debug and log.debug("Waiting input from user")
        self.selector_sprite = SelectorA(0, 0, self)
        self.selector_sprites.add(self.selector_sprite)

        # Initialize persistence settings
        PersistenceSettings.init_settings(
            self.persistence_path_from_user or self.persistence_path)

        if self.is_continue_app:
            persistence.load_app_data(self)
        else:
            create_persistence_dirs_if_necessary()

        if self.is_load_user_app:
            PersistenceSettings.init_settings(self.persistence_path)

        if not self.is_continue_app and not self.is_load_user_app:
            persistence.clear_all_persisted_data()

        create_persistence_dirs_if_necessary()

        if App.is_load_last_app_failed:
            return

        # Quick save data
        persistence.persist_app_data(self, create_backup=False)

        self.zoom_image = ZoomImage(
            0, -1000, self, num=1, name='zoom_image')

    def set_key_repeat_according_tier_mode(self):
        if self.selected_im_content:
            pg.key.set_repeat(400, 80)
            return

        pg.key.set_repeat(0)

    def update_screen(self):
        # Handle app screens
        if self.is_paused or self.is_full_screen_switch:
            self.screen_pause.start_up(
                is_full_screen_switch=self.is_full_screen_switch)
            self.set_key_repeat_according_tier_mode()
        elif self.is_help_screen:
            self.screen_help.start_up()
        elif self.is_exit_curr_app_confirm:
            self.screen_exit_current_app.start_up()
            if self.done:
                # Exit current app session
                self.exit_app_session_actions()
        else:
            # Draw sprites, etc.
            self.level.frame_images.update()
            self.level.zoom_images.update()
            self.level.draw()

            # Update score bars
            self.score_bars.update(self.level_no, self.level_no_old)
            if self.level_no != self.level_no_old:
                self.level_no_old = self.level_no

            # Draw clocks
            for clock in self.clock_sprites:
                clock.draw_text()

            # Update and draw messages
            self.text_msg_sprites.update()
            for text_msg in self.text_msg_sprites:
                text_msg.draw_text()

            # Update and draw selectors
            if self.is_selector_visible:
                self.selector_sprite.update()
                self.selector_sprites.draw(App.screen)

    def _app_loop(self):
        self.update_state_counter = -1
        while not self.done:
            self.current_time = pg.time.get_ticks()
            self.current_time_delta = pg.time.get_ticks() / 1000.0

            # Increase and check counter to delay stats x iterations
            self.update_state_counter += 1
            if self.update_state_counter > 14:
                self.update_state_counter = 0

            is_min_ticks_allowed_to_pause = (
                    self.current_time - self.start_time > MIN_TICKS_ALLOWED_TO_PAUSE)

            for event in pg.event.get():
                if event.type == pg.QUIT \
                        or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                    if self.can_user_leave_app:
                        self.is_exit_curr_app_confirm = True

                # KEYDOWN
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_f:
                        if self.can_user_leave_app and is_min_ticks_allowed_to_pause:
                            self.is_paused = True
                            self.pause_action = 'find'
                    elif event.key == pg.K_r:
                        self.restore_selected_image_last_tier_if_needed()
                    elif event.key == pg.K_d and pg.key.get_mods() & pg.KMOD_LCTRL:
                        if self.can_user_leave_app and is_min_ticks_allowed_to_pause:
                            self.is_paused = True
                    elif event.key == pg.K_F1:
                        if not self.is_exit_curr_app_confirm \
                                and self.can_user_leave_app:
                            self.is_help_screen = not self.is_help_screen
                    elif event.key == pg.K_LESS:
                        if pg.key.get_mods() & pg.KMOD_LCTRL and self.zoom_image:
                            self.zoom_image.fixed_position = None
                        elif pg.key.get_mods() & pg.KMOD_LSHIFT and self.zoom_image:
                            self.zoom_image.fixed_position = '>'
                        elif self.zoom_image:
                            self.zoom_image.fixed_position = '<'
                    elif event.key == pg.K_GREATER:
                        if pg.key.get_mods() & pg.KMOD_LCTRL and self.zoom_image:
                            self.zoom_image.fixed_position = None
                        elif self.zoom_image:
                            self.zoom_image.fixed_position = '>'
                    elif self.selected_im_content and event.key in (
                            pg.K_UP, pg.K_DOWN, pg.K_PAGEDOWN,
                            pg.K_PAGEUP, pg.K_HOME, pg.K_END):
                        navigate_isolated_content(self, event.key)
                        self.selected_im_content.calculate_content_images_position()
                    elif event.key in (pg.K_KP_ENTER, pg.K_RETURN):
                        if pg.key.get_mods() & pg.KMOD_LALT \
                                and self.can_user_leave_app and is_min_ticks_allowed_to_pause:
                            self.is_full_screen_switch = True

                # KEYUP
                elif event.type == pg.KEYUP:
                    if not pg.key.get_mods() & pg.KMOD_LCTRL and event.key == pg.K_z:
                        if is_min_ticks_allowed_to_pause:
                            if self.selected_im_content:
                                self.level.reset_tiers_and_pool_in_screen()
                            else:
                                self.level.set_only_pool_in_screen()
                    elif not pg.key.get_mods() & pg.KMOD_LCTRL and event.key in (
                            pg.K_s, pg.K_a, pg.K_b, pg.K_c, pg.K_d, pg.K_e):
                        if is_min_ticks_allowed_to_pause:
                            if self.selected_im_content:
                                self.level.reset_tiers_and_pool_in_screen()
                            else:
                                self.level.set_only_one_tier_in_screen(
                                    self.level.pg_keyboard_to_tiers_map[event.key])

                # MOUSEBUTTONDOWN
                elif event.type == pg.MOUSEBUTTONDOWN:
                    if pg.mouse.get_pressed(num_buttons=3)[0]:
                        self.mouse_pos = pg.mouse.get_pos()
                        if self.level.zoom_images:
                            self.restore_selected_image_last_tier_if_needed()
                        else:
                            handle_sprite_selector(self)
                    elif pg.mouse.get_pressed(num_buttons=3)[2]:
                        self.mouse_pos = pg.mouse.get_pos()
                        if not self.selected_image:
                            handle_sprite_selector(self, mouse_r_btn=True)
                        handle_zoom_selected_sprite(self)

                # MOUSEWHEEL
                elif event.type == pg.MOUSEWHEEL:
                    if self.selected_im_content and event.y != 0:
                        navigate_isolated_content(self, rows=-event.y)
                        self.selected_im_content.calculate_content_images_position()

                self.mouse_pos = pg.mouse.get_pos()

            # Auto quick save
            if self.can_user_leave_app \
                    and self.current_time - self.quick_save_time \
                    > TICKS_AUTO_QUICK_SAVE:
                self.is_log_debug and log.debug("Auto Quick Save")
                persistence.persist_app_data(self)
                self.quick_save_time = pg.time.get_ticks()
                TextMsg.create_abs("Auto quick saving...", self)

            # Update sprites
            self.level.update()
            self.clock_sprites.update()

            self.update_screen()

            self.clock.tick(Settings.fps)
            pg.display.flip()

    def start(self):
        pg.mouse.set_visible(False)
        App.is_exit_app = False
        App.is_load_last_app_failed = False

        App.current_app += 1
        pg.display.set_caption(self.name_short)
        self.clock = pg.time.Clock()
        self.start_time = pg.time.get_ticks()
        self.quick_save_time = self.start_time

        self.put_initial_actors_on_the_board()

        # Initialize score bars
        self.score_bars = ScoreBar(self)

        # Render text frequently used only if it is the first app
        if App.is_first_app:
            Resource.render_text_frequently_used(self)

        self.help_info = HelpInfo()
        self.debug_info = DebugInfo(self)

        # Repeat setting app start time close to the app loop
        self.start_time = pg.time.get_ticks()
        self.quick_save_time = self.start_time

        not self.done and log.info("Start app session")
        self._app_loop()
