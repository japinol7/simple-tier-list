"""Module validations."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.config.constants import (
    APP_TECH_NAME,
    APP_NAME_SHORT,
    )
from tierlist.persistence.persistence_settings import (
    PERSISTENCE_NO_SAVED_APP_DATA_MSG,
    )
from tierlist.persistence.exceptions import (
    LoadAppNoSavedAppDataException,
    LoadAppWrongVersionException,
    )
from tierlist.version import version


def validate_load_data_app_basic_metadata(app_data):
    if app_data['saved_app_data'].get('app_name') != APP_NAME_SHORT:
        raise LoadAppWrongVersionException(
            "Wrong general app metadata. "
            f"\n   Expected:     {APP_NAME_SHORT} "
            f"\n   but received: {app_data['saved_app_data'].get('app_name')}")

    if app_data['saved_app_data'].get('app_tech_name') != APP_TECH_NAME:
        raise LoadAppWrongVersionException(
            "Wrong general app metadata. "
            f"Expected: {APP_TECH_NAME} "
            f"but received: {app_data['saved_app_data'].get('app_tech_name')}")

    if app_data['saved_app_data'].get('app_version') != version.get_version():
        raise LoadAppWrongVersionException(
            "You cannot load a app from another version! "
            f"Expected: {version.get_version()} "
            f"but received: {app_data['saved_app_data'].get('app_version')}")

    if not app_data['saved_app_data'].get('continue_app'):
        raise LoadAppNoSavedAppDataException(PERSISTENCE_NO_SAVED_APP_DATA_MSG)
