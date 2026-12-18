"""Module ui_main_menu."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg
import pygame_gui as pgui

from tierlist.config.constants import (
    ALLOWED_CHARS_ALPHANUM_SPACE,
    APP_WEBSITE_URL,
    UI_Y_SPACE_BETWEEN_BUTTONS,
    UI_MAIN_THEME_FILE,
    )
from tierlist.ui.ui_main_utils.ui_main_utils import (
    clean_general_ui_items,
    create_confirmation_dialog_msg,
    create_error_dialog_msg,
    CannotDeleteAutoSavedAppException,
    reset_thumbnails_ui_action,
    restore_backup_ui_action,
    save_app_ui_action,
    save_app_directory_ui_action,
    )
from tierlist.version import version
from tierlist.persistence.persistence_settings import (
    PERSISTENCE_AUTO_SAVED_APP_NAME,
    )
from tierlist.persistence.persistence_utils import (
    get_persistence_directories,
    get_persistence_path,
    delete_persistence_saved_app,
    )
from tierlist.tools.logger.logger import log


class UIMainMenu:
    def __init__(self, app):
        self.app = app
        self.manager = pgui.UIManager(app.size, theme_path=UI_MAIN_THEME_FILE)
        self.items = {}
        self.new_app_action_func = None
        self.load_app_action_func = None
        self.save_app_action_func = None
        self.more_actions_action_func = None

        self._add_items()

    def clean_app_data(self):
        self.app = None

    def set_app_data(self, app):
        self.app = app

    def clean_ui_items(self):
        clean_general_ui_items(self)

        if self.items.get('credits_message_window'):
            self.items['credits_message_window'].kill()

        if self.items.get('new_app_confirm_dialog'):
            self.items['new_app_confirm_dialog'].kill()

        if self.items.get('delete_saved_app_confirm_dialog'):
            self.items['delete_saved_app_confirm_dialog'].kill()

    def _create_credits_dialog_msg(self):
        if self.items.get('credits_message_window'):
            self.items['credits_message_window'].kill()

        self.items['credits_message_window'] = pgui.windows \
            .ui_message_window.UIMessageWindow(
                rect=pg.Rect((340, 324), (537, 440)),
                manager=self.manager,
                html_message=
                "<p>Simple Tier List by @japinol.</p>"
                "<p>(c) Joan A. Pinol 2024, 2026, 2027.</p>"
                f"<p>Version: {version.get_version()}</p>\n"
                f'''<p>Website: <a href="{APP_WEBSITE_URL}">{APP_WEBSITE_URL}</a> </p>\n'''
                "This is a simple tier list management system "
                "that I developed mainly for my personal needs.\n"
                "<p>Have a wonderful day!\n"
                ": )</p\n\n",
                window_title="Credits",
                visible=True,
                )

    def hide_additional_app_items(self):
        self.items['load_app_selection_list'].hide()
        self.items['load_app_ok_button'].hide()
        self.items['delete_app_button'].hide()
        self.items['save_app_ok_button'].hide()
        self.items['restore_backup_button'].hide()
        self.items['reset_thumbnails_button'].hide()
        self.items['text_entry_line_filename'].hide()

        if self.items.get('new_app_confirm_dialog'):
            self.items['new_app_confirm_dialog'].hide()
        if self.items.get('credits_message_window'):
            self.items['credits_message_window'].hide()
        if self.items.get('error_message_window'):
            self.items['error_message_window'].hide()
        if self.items.get('delete_saved_app_confirm_dialog'):
            self.items['delete_saved_app_confirm_dialog'].hide()
        if self.items.get('restore_backup_confirm_dialog'):
            self.items['restore_backup_confirm_dialog'].hide()
        if self.items.get('reset_thumbnails_confirm_dialog'):
            self.items['reset_thumbnails_confirm_dialog'].hide()

    def _show_load_app_selection_items(self):
        self.items['load_app_selection_list'].set_item_list(
            get_persistence_directories())
        self.items['load_app_selection_list'].show()
        self.items['load_app_ok_button'].show()
        self.items['delete_app_button'].show()

    def new_app_tier_list_action(self):
        self.hide_additional_app_items()
        self.app.__class__.new_app = True

    def delete_app_directory_action(self):
        dir_name = self.items['load_app_selection_list'].get_single_selection()
        log.info(f"Delete Saved App: {dir_name or ''}")
        self.hide_additional_app_items()

        try:
            if dir_name.lower() == PERSISTENCE_AUTO_SAVED_APP_NAME:
                raise CannotDeleteAutoSavedAppException(
                    "You are not allowed to delete the auto saved app data directory: "
                    f"{PERSISTENCE_AUTO_SAVED_APP_NAME or ''}")

            delete_persistence_saved_app(get_persistence_path(dir_name))
        except CannotDeleteAutoSavedAppException as e:
            log.warning(f"ERROR: Cannot delete saved app: {e}")
            self.hide_additional_app_items()
            create_error_dialog_msg(
                self, f"Error: You are not allowed to delete the "
                      f"auto saved app data: {dir_name or ''}")
            return
        except Exception as e:
            log.warning(f"ERROR: Cannot delete saved app: {e}")
            self.hide_additional_app_items()
            create_error_dialog_msg(
                self, f"Error deleting saved app with name: {dir_name or ''}")
            return

        self._show_load_app_selection_items()

    def restore_backup_action(self):
        restore_backup_ui_action(self)

    def reset_thumbnails_action(self):
        reset_thumbnails_ui_action(self)

    def _add_items(self):
        def new_app_action():
            self.hide_additional_app_items()
            new_app_confirmation()

        def new_app_confirmation():
            self.hide_additional_app_items()

            create_confirmation_dialog_msg(
                self,
                "Are you sure you want to create a new Tier List?\n"
                "Any progress not fully saved to a new directory will be lost.",
                title="Create new tier list",
                action_short_text="Create",
                items_key='new_app_confirm_dialog')

        def continue_app_action():
            self.hide_additional_app_items()
            self.app.is_continue_app = True

        def load_app_action():
            self.hide_additional_app_items()
            load_app_sel_list = self.items['load_app_selection_list']
            load_app_sel_list.set_item_list(get_persistence_directories())
            load_app_sel_list.show()
            self.items['load_app_ok_button'].show()
            self.items['delete_app_button'].show()

        def load_app_directory_action():
            dir_name = self.items['load_app_selection_list'].get_single_selection()
            self.hide_additional_app_items()

            if not dir_name:
                create_error_dialog_msg(
                    self, f"Error: You must choose a saved Tier List data to load.")
                self._show_load_app_selection_items()
                return

            log.info(f"Load Saved Tier List: {dir_name or ''}")
            try:
                self.app.persistence_path_from_user = get_persistence_path(dir_name)
                self.app.is_continue_app = True
                self.app.is_load_user_app = True
            except Exception as e:
                log.warning(f"ERROR: Cannot load saved Tier List data: {e}")
                self.hide_additional_app_items()
                create_error_dialog_msg(
                    self,
                    f"Error loading saved Tier List data with name: {dir_name or ''}")

        def delete_app_directory_confirmation():
            dir_name = self.items['load_app_selection_list'].get_single_selection()
            self.hide_additional_app_items()

            if not dir_name:
                create_error_dialog_msg(
                    self, "Error: You must choose a saved Tier List data to delete.")
                self._show_load_app_selection_items()
                return

            create_confirmation_dialog_msg(
                self, f"Delete saved Tier List data with name: {dir_name or ''}",
                title="Delete saved app",
                action_short_text="Delete",
                items_key='delete_saved_app_confirm_dialog')

        def restore_backup_confirmation():
            self.hide_additional_app_items()
            create_confirmation_dialog_msg(
                self, "Restore last backup data.\nThis is a troubleshooting "
                      "action for when something goes wrong while saving the tier "
                      "state data.",
                title="Restore Last Backup Data",
                action_short_text="Restore Backup Data",
                items_key='restore_backup_confirm_dialog')

        def reset_thumbnails_confirmation():
            self.hide_additional_app_items()
            create_confirmation_dialog_msg(
                self, "Reset and delete the thumbnails on the working tier list. "
                      "They will be regenerated and saved when opening the tier list.",
                title="Reset Thumbnails",
                action_short_text="Reset Thumbnails",
                items_key='reset_thumbnails_confirm_dialog')

        def save_app_action():
            save_app_ui_action(self)

        def save_app_directory_action():
            save_app_directory_ui_action(self)

        def more_actions_action():
            self.hide_additional_app_items()
            self.items['restore_backup_button'].show()
            self.items['reset_thumbnails_button'].show()

        def show_credits_action():
            self.hide_additional_app_items()
            self._create_credits_dialog_msg()

        def quit_app_action():
            self.app.set_is_exit_app(True)

        # Set custom actions to be called automatically
        self.new_app_action_func = new_app_action
        self.load_app_action_func = load_app_action
        self.save_app_action_func = save_app_action
        self.more_actions_action_func = more_actions_action

        button_pos_x = 100
        button_pos_y = 380
        button_size = 182, 40

        # Components for: Menu buttons
        self.items['new_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="New Tier List",
            manager=self.manager,
            command=new_app_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['continue_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Do Continue Tier List",
            manager=self.manager,
            command=continue_app_action,
            visible=True,
            )

        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS * 1.5
        self.items['load_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Load",
            manager=self.manager,
            command=load_app_action,
            visible=True,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['save_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Save Full to New Dir",
            manager=self.manager,
            command=save_app_action,
            visible=True,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['more_actions_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Actions, More Actions",
            manager=self.manager,
            command=more_actions_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS * 1.5
        self.items['show_credits_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="About - Credits",
            manager=self.manager,
            command=show_credits_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['quit_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="[ESC] Quit",
            manager=self.manager,
            command=quit_app_action,
            )

        # Components for: Load app data, delete previous save data
        self.items['load_app_selection_list'] = pgui.elements \
            .ui_selection_list.UISelectionList(
            relative_rect=pg.Rect((310, 395), (285, 300)),
            manager=self.manager,
            item_list=[],
            visible=False,
            )
        self.items['load_app_ok_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((610, 500), button_size),
            text="Load Selected",
            manager=self.manager,
            command=load_app_directory_action,
            visible=False,
            )
        self.items['delete_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((610, 550), button_size),
            text="Delete Selected",
            manager=self.manager,
            command=delete_app_directory_confirmation,
            visible=False,
            )

        # Components for: Save app data
        self.items['text_entry_line_filename'] = pgui.elements.ui_text_entry_line \
            .UITextEntryLine(
            relative_rect=pg.Rect((320, 510), (390, 42)),
            manager=self.manager,
            visible=False,
            )
        self.items['text_entry_line_filename'].set_allowed_characters(
            ALLOWED_CHARS_ALPHANUM_SPACE,
            )
        self.items['save_app_ok_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((420, 568), (190, 40)),
            text="Save Current Tier List",
            manager=self.manager,
            command=save_app_directory_action,
            visible=False,
            )

        # Components for: More Actions
        self.items['restore_backup_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((310, 560), (354, 40)),
            text="Restore Last Backup Data",
            manager=self.manager,
            command=restore_backup_confirmation,
            visible=False,
            )
        self.items['reset_thumbnails_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((310, 610), (354, 40)),
            text="Reset Thumbnails",
            manager=self.manager,
            command=reset_thumbnails_confirmation,
            visible=False,
            )
