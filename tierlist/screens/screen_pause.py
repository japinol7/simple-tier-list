"""Module screen_pause."""
__author__ = 'Joan A. Pinol  (japinol)'

import logging

import pygame as pg
import pygame_gui as pgui

from tierlist.config.constants import (
    MSG_ABSOLUTE_X,
    MSG_ABSOLUTE_Y,
    )
from tierlist.tools.utils import utils_graphics as libg_jp
from tierlist.config.settings import Settings
from tierlist.screens.screen_base import ScreenBase
from tierlist.tools.logger.logger import log


class ScreenPause(ScreenBase):
    """Represents a pause screen."""

    def __init__(self, app):
        super().__init__(app)
        self.is_full_screen_switch = False
        self.ui_in_app = self.app.ui_manager.ui_in_app

    def _full_screen_switch_hook(self):
        self.is_full_screen_switch = True

    def _events_handle(self, events):
        super()._events_handle(events)
        for event in events:
            if event.type == pg.QUIT or \
                    (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                self.app.is_exit_curr_app_confirm = True
                self.done = True

            # KEYDOWN
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_d and pg.key.get_mods() & pg.KMOD_LCTRL:
                    self.done = True
                elif event.key == pg.K_F1:
                    self.app.is_help_screen = True
                    self.done = True
                elif event.key == pg.K_f and pg.key.get_mods() & pg.KMOD_LCTRL \
                        and pg.key.get_mods() & pg.KMOD_LALT:
                    ui_item = self.ui_in_app.items['filter_on_tiers_checkbox']
                    ui_item.set_state(not ui_item.get_state())
                elif event.key == pg.K_f and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if self.ui_in_app.items['filter_on_tiers_checkbox'].visible:
                        self.ui_in_app.filter_frame_image_action_func()
                    else:
                        self.app.pause_action = 'find'
                elif event.key == pg.K_a and pg.key.get_mods() & pg.KMOD_LCTRL \
                        and pg.key.get_mods() & pg.KMOD_LALT:
                    if self.ui_in_app.items['get_frame_image_button'].visible:
                        ui_item = self.ui_in_app.items['filter_only_archive_checkbox']
                        ui_item.set_state(not ui_item.get_state())
                elif event.key == pg.K_g and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if self.ui_in_app.items['get_frame_image_button'].visible:
                        self.ui_in_app.get_frame_image_action_func()
                elif event.key == pg.K_l and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_in_app.items['load_images_ok_button'].visible:
                        self.ui_in_app.load_images_action_func()
                elif event.key == pg.K_s and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_in_app.items['save_app_ok_button'].visible:
                        self.ui_in_app.save_app_action_func()
                elif event.key == pg.K_t and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_in_app.items['tier_selection_list'].visible:
                        self.ui_in_app.tiers_action_func()
                elif event.key == pg.K_a and pg.key.get_mods() & pg.KMOD_LCTRL:
                    if not self.ui_in_app.items['shuffle_pool_images_button'].visible \
                            and not self.ui_in_app.items['text_entry_line'].visible \
                            and not self.ui_in_app.items['text_entry_line_filename'].visible:
                        self.ui_in_app.more_actions_action_func()

            # KEYUP
            elif event.type == pg.KEYUP:
                if event.key == pg.K_q and pg.key.get_mods() & pg.KMOD_LCTRL:
                    self.ui_in_app.quick_save_app_action_func()

            # Debug input events - KEYDOWN
            if self.app.is_debug and event.type == pg.KEYDOWN:
                if event.key == pg.K_KP_DIVIDE and pg.key.get_mods() & pg.KMOD_LCTRL \
                        and pg.key.get_mods() & pg.KMOD_LALT:
                    if log.level != logging.DEBUG:
                        log.setLevel(logging.DEBUG)
                        self.app.__class__.is_log_debug = True
                        log.info("Set logger level to: Debug")
                    else:
                        log.setLevel(logging.INFO)
                        self.app.__class__.is_log_debug = False
                        log.info("Set logger level to: Info")

            # Manage In App UI custom actions to be called automatically
            if self.app.pause_action == 'find':
                self.ui_in_app.frame_images_action_func()

            self.app.pause_action = None

            # Manage In App UI events
            self.ui_in_app.manager.process_events(event)

            # UI events - Check Box
            if event.type in (pgui.UI_CHECK_BOX_CHECKED, pgui.UI_CHECK_BOX_UNCHECKED):
                if event.ui_element == self.ui_in_app.items.get(
                        'filter_on_tiers_checkbox', 'no_key') \
                        or event.ui_element == self.ui_in_app.items.get(
                        'filter_only_archive_checkbox', 'no_key'):
                    self.ui_in_app.filter_frame_image_action_func()

            # UI events - Confirmation Dialog
            elif event.type == pgui.UI_CONFIRMATION_DIALOG_CONFIRMED:
                if event.ui_element == self.ui_in_app.items.get(
                        'load_images_confirm_dialog', 'no_key'):
                    self.ui_in_app.load_images_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_all_tiers_items_to_pool_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_all_tiers_items_to_pool_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_archive_items_to_pool_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_archive_items_to_pool_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_tier_items_to_archive_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_tier_items_to_archive_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_pool_items_to_archive_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_pool_items_to_archive_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_archive_items_to_tier_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_archive_items_to_tier_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_pool_items_to_tier_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_pool_items_to_tier_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'move_tier_items_to_pool_confirm_dialog', 'no_key'):
                    self.ui_in_app.move_tier_items_to_pool_run_action()
                elif event.ui_element == self.ui_in_app.items.get(
                        'delete_image_confirm_dialog', 'no_key'):
                    self.ui_in_app.delete_selected_image_run_action()

            if self.done:
                self.ui_in_app.hide_additional_app_items()
                self.ui_in_app.clean_ui_items()

    def _app_loop(self):
        ui_in_app_manager = self.ui_in_app.manager
        while not self.done:
            events = pg.event.get()
            self._events_handle(events)

            try:
                ui_in_app_manager.update(self.app.current_time_delta)
            except Exception as e:
                log.warning(f"ERROR in pygame-gui libray: {e}")

            self.app.screen.blit(self.background_screenshot, (0, 0))

            # Draw rectangle to clean text messages for actions.
            # Necessary to clean text messages rendered from the main screen
            self.app.screen.fill(
                pg.Color(0, 0, 0), pg.Rect(MSG_ABSOLUTE_X, MSG_ABSOLUTE_Y, 759, 31))

            # Draw rectangle under checkbox components when visible
            if self.ui_in_app.items['filter_on_tiers_checkbox'].visible:
                self.app.screen.fill(
                    pg.Color(32, 32, 32), pg.Rect(1124, 547, 194, 40))
                self.app.screen.fill(
                    pg.Color(32, 32, 32), pg.Rect(1124, 590, 194, 40))

            ui_in_app_manager.draw_ui(self.app.screen)

            # Update and draw clocks
            self.app.clock_sprites.update()
            for clock in self.app.clock_sprites:
                clock.draw_text()

            # Update and draw messages
            self.app.text_msg_sprites.update()
            for text_msg in self.app.text_msg_sprites:
                text_msg.draw_text()

            pg.display.flip()
            self.app.clock.tick(Settings.fps_in_app_menu)

    def start_up(
            self, current_time=None, is_full_screen_switch=False,
            *args, **kwargs
        ):
        self.background_screenshot.blit(self.app.screen, (0, 0))

        pg.mouse.set_visible(True)
        self.is_full_screen_switch = is_full_screen_switch
        if self.is_full_screen_switch:
            self._full_screen_switch_hook()
            libg_jp.full_screen_switch(self.app)

        super().start_up(current_time=self.app.current_time)

        if self.app.selected_image:
            self.ui_in_app.items['delete_selected_image_button'].enable()
            self.ui_in_app.items['hide_selected_image_button'].enable()
        else:
            self.ui_in_app.items['delete_selected_image_button'].disable()
            self.ui_in_app.items['hide_selected_image_button'].disable()

        self._app_loop()

        self.app.is_paused = False
        self.app.is_full_screen_switch = False
        pg.mouse.set_visible(False)
