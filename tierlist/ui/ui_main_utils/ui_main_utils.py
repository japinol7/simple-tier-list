"""Module ui_main_utils."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg
import pygame_gui as pgui

from tierlist.models.actors.text_msgs import TextMsg
from tierlist.persistence import persistence
from tierlist.persistence.persistence_settings import (
    PERSISTENCE_AUTO_SAVED_APP_NAME,
    PERSISTENCE_PATH_THUMBNAILS,
    )
from tierlist.persistence.persistence_utils import (
    get_persistence_can_continue_app,
    get_persistence_directories,
    get_persistence_path,
    copy_persistence_saved_app,
    are_there_backup_data_files,
    restore_backup_data_files,
    )
from tierlist.tools.utils.utils import delete_directory
from tierlist.tools.logger.logger import log


class InvalidDirectoryNameException(Exception):
    pass


class CannotDeleteAutoSavedAppException(Exception):
    pass


class CannotSaveEmptyAppException(Exception):
    pass


class SaveNameMustBeDiffToAutoSavedAppException(Exception):
    pass


def clean_general_ui_items(obj):
    if obj.items.get('text_message_window'):
        obj.items['text_message_window'].kill()

    if obj.items.get('error_message_window'):
        obj.items['error_message_window'].kill()


def create_text_dialog_msg(
        obj, text, title="Message", rect=None, visible=True
    ):
    if obj.items.get('text_message_window'):
        obj.items['text_message_window'].kill()

    obj.items['text_message_window'] = pgui.windows.ui_message_window. \
        UIMessageWindow(
            rect=rect or pg.Rect((406, 450), (350, 194)),
            manager=obj.manager,
            html_message=text,
            window_title=title,
            object_id=pgui.core.ObjectID(
                class_id='@dialog_msgs', object_id='#text_msg'),
            visible=visible,
            )


def create_error_dialog_msg(obj, text, rect=None, visible=True):
    if obj.items.get('error_message_window'):
        obj.items['error_message_window'].kill()

    obj.items['error_message_window'] = pgui.windows.ui_message_window. \
        UIMessageWindow(
            rect=rect or pg.Rect((406, 450), (350, 194)),
            manager=obj.manager,
            html_message=text,
            window_title="ERROR",
            object_id=pgui.core.ObjectID(
                class_id='@dialog_msgs', object_id='#error_msg'),
            visible=visible,
            )


def create_confirmation_dialog_msg(
        obj, text, title, action_short_text,
        items_key, visible=True
    ):
    if obj.items.get(items_key):
        obj.items[items_key].kill()

    obj.items[items_key] = pgui.windows.ui_confirmation_dialog. \
        UIConfirmationDialog(
            rect=pg.Rect((406, 450), (350, 205)),
            manager=obj.manager,
            action_long_desc=text,
            window_title=title,
            action_short_name=action_short_text,
            blocking=True,
            visible=visible,
            )


def save_app_ui_action(ui_manager):
    ui_manager.hide_additional_app_items()
    ui_manager.items['save_app_ok_button'].show()
    ui_manager.items['text_entry_line_filename'].show()
    ui_manager.items['text_entry_line_filename'].focus()


def quick_save_app_ui_action(ui_manager):
    ui_manager.hide_additional_app_items()
    persistence.persist_app_data(ui_manager.app)

    TextMsg.create_abs("Quick saving...", ui_manager.app)

    ui_manager.app.quick_save_time = pg.time.get_ticks()


def reset_thumbnails_ui_action(ui_manager):
    ui_manager.hide_additional_app_items()
    delete_directory(PERSISTENCE_PATH_THUMBNAILS)


def restore_backup_ui_action(ui_manager):
    ui_manager.hide_additional_app_items()

    if not are_there_backup_data_files():
        create_error_dialog_msg(
            ui_manager,
            "Error: No backup data found for the current tier list.")
        return

    restore_backup_data_files()


def save_app_directory_ui_action(
        ui_manager, persist_app_before_copy=False
    ):
    ui_manager.hide_additional_app_items()
    dir_dest_name = ui_manager.items['text_entry_line_filename'].get_text().strip()
    log.info(f"Save Tier List data in new directory with name: {dir_dest_name}")
    try:
        if not persist_app_before_copy and not get_persistence_can_continue_app():
            raise CannotSaveEmptyAppException("Cannot save an empty Tier List.")
        if len(dir_dest_name) < 3:
            raise InvalidDirectoryNameException(
                f"Your Tier List data name must have at least 3 chars. "
                f"Name: {dir_dest_name or ''}")
        if len(dir_dest_name) > 30:
            raise InvalidDirectoryNameException(
                f"Your Tier List data name must have a maximum of 30 chars. "
                f"Name: {dir_dest_name or ''}")
        if dir_dest_name.lower() == PERSISTENCE_AUTO_SAVED_APP_NAME:
            raise SaveNameMustBeDiffToAutoSavedAppException(
                "You cannot use this name. It is reserved for the system: "
                f"{PERSISTENCE_AUTO_SAVED_APP_NAME or ''}")
        if dir_dest_name in get_persistence_directories():
            raise InvalidDirectoryNameException(
                f"There is already one saved Tier List data with this "
                f"name: {dir_dest_name or ''}")

        if persist_app_before_copy:
            persistence.persist_app_data(ui_manager.app)

        copy_persistence_saved_app(
            get_persistence_path('save_data'), get_persistence_path(dir_dest_name))

        if not ui_manager.app.is_start_screen:
            TextMsg.create_abs(
                "Saving full tier list to new directory...",
                ui_manager.app)

    except CannotSaveEmptyAppException as e:
        log.warning(f"ERROR: Cannot save current Tier List: {e}")
        create_error_dialog_msg(ui_manager, f"Error Saving Tier List data: {e}")
    except InvalidDirectoryNameException as e:
        log.warning(f"ERROR: Cannot Save working Tier List data: {e}")
        create_error_dialog_msg(ui_manager, f"Error Saving Tier List data: {e}")
    except SaveNameMustBeDiffToAutoSavedAppException as e:
        log.warning(f"ERROR: Cannot Save working Tier List data: {e}")
        create_error_dialog_msg(ui_manager, f"Error Saving Tier List data: {e}")
    except Exception as e:
        log.warning(f"ERROR: Cannot Save working Tier List data: {e}")
        create_error_dialog_msg(
            ui_manager,
            f"Error Saving Tier List data with name: {dir_dest_name or ''}")
