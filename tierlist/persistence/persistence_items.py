"""Module persistence_items."""
__author__ = 'Joan A. Pinol  (japinol)'

from copy import deepcopy

from tierlist.config.constants import (
    FRAME_IMAGES_MAX,
    TIER_ARCHIVED_NAME,
    )
from tierlist.models.actors.actor_types import ActorType
from tierlist.models.actors.actors import Actor, ActorItem
from tierlist.models.actors import items as items_module
from tierlist.persistence.persistence_settings import (
    APP_DATA_HEADER,
    PERSISTENCE_NO_SAVED_APP_DATA_MSG,
    PERSISTENCE_PATH_IMAGES,
    PersistenceSettings,
    )
from tierlist.persistence.exceptions import (
    LoadAppItemsException,
    LoadAppNoSavedAppDataException,
    )
from tierlist.persistence.persistence_utils import (
    load_data_from_file,
    save_data_to_file,
    )
from tierlist.persistence.validations import (
    validate_load_data_app_basic_metadata,
    )
from tierlist.tools.logger.logger import log


def persist_app_items_data(app):
    _persist_items_not_initial_data(app)


def load_app_items_data(app):
    _load_items_not_initial_data(app)


def _persist_items_not_initial_data(app):
    app.is_debug and log.debug(
        "Save working Tier List data items: Not initial actors")
    app_data = deepcopy(APP_DATA_HEADER)
    items_data = ActorItem.get_items_not_initial_actor_stats_to_persist(app)
    app_data.update(items_data)
    save_data_to_file(
        PersistenceSettings.settings['items_new_file'], app_data)


def validate_load_data_basic_structure(items_data):
    if (not items_data or not isinstance(items_data.get('saved_app_data'), dict)
            or not isinstance(items_data.get('app_levels'), dict)):
        raise LoadAppItemsException("No Tier List data or invalid format!")


def _load_items_not_initial_data(app):
    app.is_debug and log.debug(
        "Load last saved Tier List data items: Not initial actors")
    items_data = load_data_from_file(
        PersistenceSettings.settings['items_new_file'])

    validate_load_data_basic_structure(items_data)
    validate_load_data_app_basic_metadata(items_data)

    if items_data.get('no_saved_app_data'):
        raise LoadAppNoSavedAppDataException(PERSISTENCE_NO_SAVED_APP_DATA_MSG)

    for level_id, level_data in items_data['app_levels'].items():
        level = app.levels[int(level_id) - 1]
        tiers = []
        items = []
        im_count = 0
        for item_id, item_data in level_data['items'].items():
            if item_data['type'] != ActorType.FRAME_IMAGE.name:
                continue
            if im_count >= FRAME_IMAGES_MAX:
                log.warning(f"Max limit of {FRAME_IMAGES_MAX} items exceeded. "
                            "Further items will be ignored.")
                break
            im_count += 1
            kwargs_ = {
                'num': im_count,
                'name': item_data['name'],
                }
            item = Actor.factory(
                items_module,
                item_data['type_name'],
                x=0,
                y=-500,
                app=app,
                kwargs=kwargs_,
                )
            data_tier = item_data['tier'] or ''
            if data_tier == TIER_ARCHIVED_NAME:
                item_tier = level.tier_archive
                item_tier.content_tier.append_content_image(
                    item, calc_positions=False)
                tiers.append(item_tier)
            elif data_tier:
                item_tier = level.tiers_names[data_tier]
                item_tier.content_tier.append_content_image(
                    item, calc_positions=False)
                tiers.append(item_tier)
            else:
                app.images_pool.append_content_image(
                    item, calc_positions=False)
            items.append(item)

        # Calculate content tiers images position
        for tier in tiers:
            tier.content_tier.calculate_content_images_position()

        level.add_actors(items)

        # Add frame new images that are in the folder but not in the save file
        # to the pool of images.
        app.level.add_frame_images_from_directory(
            app, PERSISTENCE_PATH_IMAGES)
