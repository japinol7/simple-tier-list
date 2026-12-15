"""Module persistence_settings."""
__author__ = 'Joan A. Pinol  (japinol)'

import os

from tierlist.config.constants import (
    APP_TECH_NAME,
    APP_NAME_SHORT,
    )
from tierlist.tools.logger.logger import log
from tierlist.version import version

PERSISTENCE_AUTO_SAVED_APP_NAME = 'save_data'
PERSISTENCE_BASE_PATH_DEFAULT = os.path.join('save_data')
PERSISTENCE_PATH_DEFAULT = os.path.join(
    'save_data', PERSISTENCE_AUTO_SAVED_APP_NAME)
PERSISTENCE_PATH_BACKUP = os.path.join(PERSISTENCE_PATH_DEFAULT, 'backup')
PERSISTENCE_PATH_IMAGES = os.path.join(PERSISTENCE_PATH_DEFAULT, 'images')
PERSISTENCE_PATH_THUMBNAILS = os.path.join(PERSISTENCE_PATH_IMAGES, 'thumbnails')
PERSISTENCE_UPLOAD_IM_PATH = os.path.join('upload_images')

PERSISTENCE_USER_FILENAME = 'user.json'
PERSISTENCE_ITEMS_FILENAME = 'items_not_initial.json'
PERSISTENCE_C_CONTINUE_FILENAME = 'can_continue_app.json'

PERSISTENCE_USER_FILE_PATH = os.path.join(
    PERSISTENCE_PATH_DEFAULT, PERSISTENCE_USER_FILENAME)
PERSISTENCE_ITEMS_FILE_PATH = os.path.join(
    PERSISTENCE_PATH_DEFAULT, PERSISTENCE_ITEMS_FILENAME)
PERSISTENCE_C_CONTINUE_FILE_PATH = os.path.join(
    PERSISTENCE_PATH_DEFAULT, PERSISTENCE_C_CONTINUE_FILENAME)

PERSISTENCE_USER_FILE_BK_PATH = os.path.join(
    PERSISTENCE_PATH_BACKUP, PERSISTENCE_USER_FILENAME)
PERSISTENCE_ITEMS_FILE_BK_PATH = os.path.join(
    PERSISTENCE_PATH_BACKUP, PERSISTENCE_ITEMS_FILENAME)
PERSISTENCE_C_CONTINUE_FILE_BK_PATH = os.path.join(
    PERSISTENCE_PATH_BACKUP, PERSISTENCE_C_CONTINUE_FILENAME)

PERSISTENCE_NO_SAVED_APP_DATA_MSG = (
    "No Tier List data to load or invalid format!")
APP_DATA_HEADER = {
    'saved_app_data': {
        'app_name': APP_NAME_SHORT,
        'app_tech_name': APP_TECH_NAME,
        'app_version': version.get_version(),
        "continue_app": True,
        },
    }


class PersistenceSettings:
    settings = {}

    @classmethod
    def init_settings(cls, persistence_path):
        log.debug(f"{persistence_path=}")
        cls.settings.update({
            'pc_file': os.path.join(persistence_path, PERSISTENCE_USER_FILENAME),
            'items_new_file': os.path.join(persistence_path, PERSISTENCE_ITEMS_FILENAME),
            'can_continue_app_file': os.path.join(
                persistence_path, PERSISTENCE_C_CONTINUE_FILENAME),
            'images_load_directory': os.path.join(persistence_path, "images"),
            })
