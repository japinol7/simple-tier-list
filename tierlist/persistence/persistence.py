"""Module persistence."""
__author__ = 'Joan A. Pinol  (japinol)'

from copy import deepcopy
import os
import traceback

from tierlist.persistence.persistence_settings import (
    APP_DATA_HEADER,
    PersistenceSettings,
    PERSISTENCE_PATH_DEFAULT,
    PERSISTENCE_PATH_IMAGES,
    PERSISTENCE_USER_FILE_PATH,
    PERSISTENCE_ITEMS_FILE_PATH,
    PERSISTENCE_C_CONTINUE_FILE_PATH,
    )
from tierlist.persistence.exceptions import (
    LoadAppException,
    LoadAppNoSavedAppDataException,
    LoadAppWrongVersionException,
    )
from tierlist.persistence.persistence_pc import (
    load_app_pc_data,
    persist_app_pc_data,
    )
from tierlist.persistence.persistence_items import (
    load_app_items_data,
    persist_app_items_data,
    )
from tierlist.persistence.persistence_utils import (
    save_data_to_file,
    create_persistence_dirs_if_necessary,
    copy_backup_data_files,
    )
from tierlist.tools.utils.utils import delete_directory, copy_directory
from tierlist.ui.ui_main_utils.ui_main_utils import create_error_dialog_msg
from tierlist.tools.logger.logger import log


def persist_app_data(app, create_backup=True):
    app.is_log_debug and log.debug("Save working Tier List data")
    app.__class__.is_load_last_app_failed = False

    if create_backup:
        copy_backup_data_files()

    persist_app_can_continue_data()
    persist_app_pc_data(app)
    persist_app_items_data(app)
    create_persistence_dirs_if_necessary()


def clear_all_persisted_data():
    log.info("Clean last saved Tier List data")

    # Recreate working tier list directory
    if os.path.isdir(PERSISTENCE_PATH_DEFAULT):
        delete_directory(PERSISTENCE_PATH_DEFAULT)

    create_persistence_dirs_if_necessary()

    _clear_persisted_data_file(PERSISTENCE_USER_FILE_PATH, 'user')
    _clear_persisted_data_file(PERSISTENCE_ITEMS_FILE_PATH, 'app_levels')
    _clear_persisted_data_file(PERSISTENCE_C_CONTINUE_FILE_PATH, 'can_continue_app')


def _clear_persisted_data_file(file_name, key_to_add):
    app_data = deepcopy(APP_DATA_HEADER)
    app_data['saved_app_data']['continue_app'] = False
    app_data[key_to_add] = {}
    save_data_to_file(file_name, app_data)


def persist_app_can_continue_data():
    if not os.path.isdir(PERSISTENCE_PATH_DEFAULT):
        os.mkdir(PERSISTENCE_PATH_DEFAULT)

    app_data = deepcopy(APP_DATA_HEADER)
    app_data['saved_app_data']['continue_app'] = True
    app_data['can_continue_app'] = {}
    save_data_to_file(PersistenceSettings.settings['can_continue_app_file'], app_data)


def load_app_data(app):
    def set_app_done():
        app.done = True
        app.__class__.is_load_last_app_failed = True
        app.level.clean_data(app)
        if app.ui_manager:
            app.ui_manager.clean_app_data()

    if not app.is_load_user_app:
        log.info("Load current Tier List data")
    else:
        _copy_app_data_images_to_load(app)

    log_error_msg = "Error loading last saved Tier List data"
    try:
        create_persistence_dirs_if_necessary()
        load_app_items_data(app)
        load_app_pc_data(app)
    except LoadAppWrongVersionException as e:
        log.warning("%s: %s", log_error_msg, e)
        set_app_done()
        return
    except LoadAppNoSavedAppDataException as e:
        log.warning("%s: %s", log_error_msg, e)
        set_app_done()
        create_error_dialog_msg(
            app.ui_manager.ui_main_menu, f"{log_error_msg}:\n{e}")
        return
    except LoadAppException as e:
        log.warning("%s: %s", log_error_msg, e)
        set_app_done()
        return
    except Exception as e:
        if app.is_debug:
            traceback.print_tb(e.__traceback__)
            log.warning("%s: %s", log_error_msg, e)
        else:
            log.warning("%s", log_error_msg)
        set_app_done()
        return

    app.__class__.is_load_last_app_failed = False


def _copy_app_data_images_to_load(app):
    if not app.is_load_user_app:
        return

    images_load_path = PersistenceSettings.settings['images_load_directory']
    app.is_log_debug and log.debug(
        "Copy images from load path: %s", images_load_path)

    try:
        if os.path.isdir(PERSISTENCE_PATH_DEFAULT):
            delete_directory(PERSISTENCE_PATH_DEFAULT)

        if os.path.isdir(images_load_path):
            copy_directory(images_load_path, PERSISTENCE_PATH_IMAGES)

    except Exception as e:
        log.warning(f"ERROR: Cannot restore images folder from the load path: {e}")

    create_persistence_dirs_if_necessary()
