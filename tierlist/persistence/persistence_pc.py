"""Module persistence_pc."""
__author__ = 'Joan A. Pinol  (japinol)'

from copy import deepcopy

from tierlist.models.actors.user import User
from tierlist.persistence.persistence_settings import (
    APP_DATA_HEADER,
    PersistenceSettings,
    )
from tierlist.persistence.exceptions import (
    LoadAppPcException,
    )
from tierlist.persistence.persistence_utils import (
    load_data_from_file,
    save_data_to_file,
    )
from tierlist.persistence.validations import (
    validate_load_data_app_basic_metadata,
    )
from tierlist.tools.logger.logger import log


def persist_app_pc_data(app):
    app.is_debug and log.debug("Save working Tier List data PC")

    app_data = deepcopy(APP_DATA_HEADER)
    pc_data = User.get_stats_to_persist(app)
    app_data.update(pc_data)
    save_data_to_file(PersistenceSettings.settings['pc_file'], app_data)


def load_app_pc_data(app):
    app.is_debug and log.debug("Load last saved Tier List data PC")
    _load_pc_data(app)


def validate_load_data_basic_structure(pc_data):
    if (not pc_data or not isinstance(pc_data.get('saved_app_data'), dict)
            or not isinstance(pc_data.get('user'), dict)):
        raise LoadAppPcException("No Tier List data or invalid format!")


def _load_pc_data(app):
    pc_data = load_data_from_file(PersistenceSettings.settings['pc_file'])

    validate_load_data_basic_structure(pc_data)
    validate_load_data_app_basic_metadata(pc_data)

    # Deactivate sound options in this version
    # pc_data = pc_data['user']
    #
    # app.sound_effects = pc_data['sound_effects']
    # app.is_music_paused = pc_data['is_music_paused']
