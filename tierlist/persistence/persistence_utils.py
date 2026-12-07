"""Module persistence_utils."""
__author__ = 'Joan A. Pinol  (japinol)'

import json
import os
import shutil

from tierlist.config.constants import JSON_INDENT_SIZE
from tierlist.persistence.persistence_settings import (
    PERSISTENCE_BASE_PATH_DEFAULT,
    PERSISTENCE_AUTO_SAVED_APP_NAME,
    PERSISTENCE_PATH_DEFAULT,
    PERSISTENCE_PATH_IMAGES,
    PersistenceSettings,
    )
from tierlist.tools.logger.logger import log


def load_data_from_file(file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as file_in:
            data_json = json.load(file_in)
    except Exception as e:
        return {}

    return data_json


def save_data_to_file(file_name, data):
    data_json = json.dumps(data, indent=JSON_INDENT_SIZE)
    with open(file_name, 'w', encoding='utf-8') as file_out:
        file_out.write(data_json)


def is_json_serializable(obj):
    try:
        json.dumps(obj)
    except (TypeError, OverflowError):
        return False
    return True


def get_persistence_path(path):
    return os.path.join(PERSISTENCE_BASE_PATH_DEFAULT, path)


def get_persistence_directories():
    try:
        with os.scandir(PERSISTENCE_BASE_PATH_DEFAULT) as entries:
            return sorted([
                entry.name
                for entry in entries
                if entry.is_dir(follow_symlinks=False)
                   and entry.name.lower() != PERSISTENCE_AUTO_SAVED_APP_NAME
                ])

    except OSError as e:
        log.warning(
            "Cannot access persistence directory '%s': %s",
            PERSISTENCE_BASE_PATH_DEFAULT,
            e)
        return []


def get_persistence_can_continue_app():
    data = load_data_from_file(PersistenceSettings.settings['can_continue_app_file'])

    # Validate data basic structure
    if (not data or not isinstance(data.get('saved_app_data'), dict)
            or not isinstance(data.get('can_continue_app'), dict)):
        return False

    # Validate continue app value
    if not data['saved_app_data'].get('continue_app', False):
        return False

    return True


def create_persistence_dirs_if_necessary():
    dir_path_thumbnails = os.path.join(
        PERSISTENCE_PATH_DEFAULT, 'images', 'thumbnails')

    if not os.path.isdir(PERSISTENCE_BASE_PATH_DEFAULT):
        os.mkdir(PERSISTENCE_BASE_PATH_DEFAULT)

    if not os.path.isdir(PERSISTENCE_PATH_DEFAULT):
        os.mkdir(PERSISTENCE_PATH_DEFAULT)

    if not os.path.isdir(PERSISTENCE_PATH_IMAGES):
        os.mkdir(PERSISTENCE_PATH_IMAGES)

    if not os.path.isdir(dir_path_thumbnails):
        os.mkdir(dir_path_thumbnails)


def copy_persistence_saved_app(path_src, path_dest):
    shutil.copytree(path_src, path_dest)


def delete_persistence_saved_app(path):
    shutil.rmtree(path)
