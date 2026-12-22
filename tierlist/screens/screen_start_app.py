"""Module screen_start_app."""
__author__ = 'Joan A. Pinol  (japinol)'

import logging

import pygame as pg
import pygame_gui as pgui

from tierlist.resources import Resource
from tierlist.config.settings import Settings
from tierlist.screens.screen_base import ScreenBase
from tierlist.tools.logger.logger import log


class ScreenStartApp(ScreenBase):
    """Represents a Start App screen."""

    def __init__(self, app):
        super().__init__(app)
        self.ui_main_menu = self.app.ui_manager.ui_main_menu

    def _draw(self):
        super()._draw()

        self.app.screen.blit(
            Resource.images['screen_start'],
            (Settings.screen_width // 2 - Resource.images['screen_start'].get_width() // 2, 0))
        self.app.screen.blit(
            Resource.images['help_key'], (Settings.help_key_pos[0], Settings.help_key_pos[1]))
        self.app.screen.blit(
            Resource.images['im_simple_tier_list_title'],
            (Settings.screen_width // 2 - Resource.images['im_simple_tier_list_title'] \
             .get_width() // 3, 13))
        self.app.screen.blit(Resource.images['logo_jp'], (1506, 7))

    def _events_handle(self, events):
        super()._events_handle(events)
        for event in events:
            if event.type == pg.QUIT \
                    or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                self.app.set_is_exit_app(True)

            # KEYDOWN
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_F1:
                    self.app.screen_help.start_up()
                    self.done = True
                elif event.key == pg.K_d:
                    if pg.key.get_mods() & pg.KMOD_LCTRL:
                        self.app.is_continue_app = True
                elif event.key == pg.K_l and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_main_menu.items['load_app_ok_button'].visible:
                        self.ui_main_menu.load_app_action_func()
                elif event.key == pg.K_s and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_main_menu.items['save_app_ok_button'].visible:
                        self.ui_main_menu.save_app_action_func()
                elif event.key == pg.K_a and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_main_menu.items['reset_thumbnails_button'].visible \
                            and not self.ui_main_menu.items['text_entry_line_filename'].visible:
                        self.ui_main_menu.more_actions_action_func()
                elif event.key == pg.K_KP_DIVIDE:
                    if self.app.is_debug and pg.key.get_mods() & pg.KMOD_LCTRL \
                            and pg.key.get_mods() & pg.KMOD_LALT:
                        if log.level != logging.DEBUG:
                            log.setLevel(logging.DEBUG)
                            self.app.__class__.is_log_debug = True
                            log.info("Set logger level to: Debug")
                        else:
                            log.setLevel(logging.INFO)
                            self.app.__class__.is_log_debug = False
                            log.info("Set logger level to: Info")

            # KEYUP
            if self.app.is_debug and event.type == pg.KEYUP:
                if event.key == pg.K_n and pg.key.get_mods() & pg.KMOD_LCTRL:
                    self.ui_main_menu.new_app_action_func()

            # Manage Main Menu UI events
            self.ui_main_menu.manager.process_events(event)

            # UI events - Confirmation Dialog
            if event.type == pgui.UI_CONFIRMATION_DIALOG_CONFIRMED:
                if event.ui_element == self.ui_main_menu.items.get(
                        'new_app_confirm_dialog', 'no_key'):
                    self.ui_main_menu.new_app_tier_list_action()
                elif event.ui_element == self.ui_main_menu.items.get(
                        'delete_saved_app_confirm_dialog', 'no_key'):
                    self.ui_main_menu.delete_app_directory_action()
                elif event.ui_element == self.ui_main_menu.items.get(
                        'reset_thumbnails_confirm_dialog', 'no_key'):
                    self.ui_main_menu.reset_thumbnails_action()
                elif event.ui_element == self.ui_main_menu.items.get(
                        'restore_backup_confirm_dialog', 'no_key'):
                    self.ui_main_menu.restore_backup_action()

        if self.app.is_exit_app:
            self.app.is_start_screen = False
            self.done = True
        elif self.app.__class__.new_app:
            self.app.is_start_screen = False
            self.app.is_continue_app = False
            self.done = True
        elif self.app.is_continue_app:
            self.app.is_start_screen = False
            self.done = True

        if self.done:
            self.ui_main_menu.hide_additional_app_items()
            self.ui_main_menu.clean_ui_items()

    def _app_loop(self):
        ui_in_app_manager = self.ui_main_menu.manager
        clock = pg.time.Clock()
        while not self.done:
            events = pg.event.get()
            self._events_handle(events)

            try:
                ui_in_app_manager.update(self.app.current_time_delta)
            except Exception as e:
                log.warning(f"ERROR in pygame-gui libray: {e}")

            self._draw()
            ui_in_app_manager.draw_ui(self.app.screen)

            pg.display.flip()
            clock.tick(Settings.fps_paused)

    def start_up(self, current_time=None, *args, **kwargs):
        super().start_up(current_time=self.app.current_time)

        self.app.is_start_screen = True
        self.app.persistence_path_from_user = ''

        self._app_loop()
