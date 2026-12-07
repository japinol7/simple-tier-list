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
from tierlist.models.actors.actors import ActorItem, Actor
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
        # Calculate positions for the 'selected tier' state
        if self.app.selected_tier:
            pos_x, pos_y = 192, 45

            if self.app.sel_tier_page < 0:
                self.app.sel_tier_page = 0

            # Calculate pagination offset
            if len(self.content_images) <= 84:
                offset = 0
            else:
                max_page = len(self.content_images) // 12
                if self.app.sel_tier_page > max_page:
                    self.app.sel_tier_page = max_page
                offset = self.app.sel_tier_page * 12

            for i, sprite in enumerate(self.content_images):
                if i < offset:
                    sprite.rect.x = -500
                    sprite.rect.y = -500
                    continue

                sprite.rect.x = pos_x
                sprite.rect.y = pos_y
                if (i + 1) % 12 == 0:
                    pos_x = 192
                    pos_y += 194
                    continue

                pos_x += sprite.rect.w + 18

            return

        # Calculate positions for normal state
        for i, sprite in enumerate(self.content_images):
            sprite.rect.x = self.rect.x + (sprite.rect.w + 18) * i
            sprite.rect.y = self.rect.y

    def append_content_image(self, content_image, calc_positions=True):
        self.content_images.append(content_image)
        content_image.tier = self

        if calc_positions:
            self.calculate_content_images_position()

        content_image.clean_previous_tier_position()

    def insert_content_image(self, i, content_image):
        self.content_images.insert(i, content_image)
        content_image.tier = self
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
