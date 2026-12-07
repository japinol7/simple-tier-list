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
PERSISTENCE_AUTO_SAVED_APP_IMAGES_NAME = 'images'
PERSISTENCE_PATH_IMAGES = os.path.join(
    PERSISTENCE_PATH_DEFAULT, PERSISTENCE_AUTO_SAVED_APP_IMAGES_NAME)
PERSISTENCE_UPLOAD_IM_PATH = os.path.join('upload_images')

PERSISTENCE_NO_SAVED_APP_DATA_MSG = (
    "No saved data to load. Maybe last app ended with a App Over or a Win?")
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
            'pc_file': os.path.join(persistence_path, "user.json"),
            'items_new_file': os.path.join(persistence_path, "items_not_initial.json"),
            'can_continue_app_file': os.path.join(
                persistence_path, "can_continue_app.json"),
            'images_load_directory': os.path.join(persistence_path, "images"),
            })
