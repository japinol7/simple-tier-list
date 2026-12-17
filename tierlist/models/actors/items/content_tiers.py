"""Module content_tiers."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg

from tierlist.config.constants import (
    BM_TIERS_FOLDER,
    TIER_ARCHIVED_NAME,
    TIER_NUM_NAMES_MAP,
    IM_SIZE,
    )
from tierlist.models.actors.actor_types import (
    ActorCategoryType,
    ActorType,
    )
from tierlist.models.actors.actors import (
    ActorItem,
    Actor,
    )
from tierlist.models.actors.actor_utils import (
    calculate_content_images_position,
    )
from tierlist.models.stats import Stats
from tierlist.tools.utils.utils import Size


class ContentTier(ActorItem):
    """Represents a content_tier."""

    def __init__(self, x, y, app, num=0, name=None, owner=None):
        self.file_folder = BM_TIERS_FOLDER
        self.file_name_key = 'im_content_tiers'
        self.owner = owner or app.user
        self.images_sprite_no = 1
        self.category_type = ActorCategoryType.CONTENT_TIER
        self.num = num
        self.file_mid_prefix = '01'
        self.type = ActorType.CONTENT_TIER
        self.stats = Stats()
        self.size = Size(2420, IM_SIZE)
        self.content_images = []
        self.max_content_images_on_screen = 12
        self.is_pool = False
        self.archive = False

        if name is None:
            name = TIER_NUM_NAMES_MAP[num]

        if name == TIER_ARCHIVED_NAME:
            self.archive = True

        super().__init__(x, y, app, name=name)

    def init_after_load_sprites_hook(self):
        im = pg.transform.smoothscale(
            Actor.sprite_images[self.sprite_images_key][0], self.size)
        Actor.sprite_images[self.sprite_images_key] = im, [im]
        self.rect.w, self.rect.h = self.size.w, self.size.h

    def calculate_content_images_position(self):
        calculate_content_images_position(self, self.app)

    def append_content_image(self, content_image, calc_positions=True):
        self.content_images.append(content_image)
        content_image.tier = self
        content_image.pool = None

        if calc_positions:
            self.calculate_content_images_position()

        content_image.clean_previous_tier_position()

    def insert_content_image(self, i, content_image):
        self.content_images.insert(i, content_image)
        content_image.tier = self
        content_image.pool = None
        self.calculate_content_images_position()
        content_image.clean_previous_tier_position()

    def remove_content_image(self, content_image):
        # Update previous tier position of the content image
        content_image.previous_tier = content_image.tier
        if content_image.tier:
            i = content_image.tier.content_images.index(content_image)
            content_image.previous_pos_index = i

        self.content_images.remove(content_image)
        self.calculate_content_images_position()
        content_image.tier = None
