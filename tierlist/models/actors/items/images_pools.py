"""Module images_pools."""
__author__ = 'Joan A. Pinol  (japinol)'

from random import shuffle

import pygame as pg

from tierlist.config.constants import (
    BITMAPS_FOLDER,
    IM_SIZE,
    SCREEN_WIDTH,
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
    draw_content_head_name,
    )
from tierlist.models.stats import Stats
from tierlist.tools.utils.utils import Size, Point


class ImagesPool(ActorItem):
    """Represents a pool of images."""

    def __init__(self, x, y, app, name=None, owner=None):
        self.file_folder = BITMAPS_FOLDER
        self.file_name_key = 'im_images_pool'
        self.owner = owner or app.user
        self.images_sprite_no = 1
        self.category_type = ActorCategoryType.IMAGES_POOL
        self.file_mid_prefix = '01'
        self.type = ActorType.IMAGES_POOL
        self.stats = Stats()
        self.size = Size(SCREEN_WIDTH, IM_SIZE + 60)
        self.content_images = []
        self.is_pool = True
        self.text_pos = Point(IM_SIZE // 2 - 30, IM_SIZE // 2 - 10)
        self.is_full_canvas = False

        if name is None:
            name = 'Pool'

        super().__init__(x, y, app, name=name)

    def init_after_load_sprites_hook(self):
        im = pg.transform.smoothscale(
            Actor.sprite_images[self.sprite_images_key][0], self.size)
        Actor.sprite_images[self.sprite_images_key] = im, [im]
        self.rect.w, self.rect.h = self.size.w, self.size.h

    def calculate_content_images_position(self):
        calculate_content_images_position(self, self.app)

    def draw_head(self):
        self.app.screen.fill(
            pg.Color(62, 62, 62), pg.Rect(0, 1200, IM_SIZE, IM_SIZE))
        self.draw_name()

    def draw_name(self):
        draw_content_head_name(self)

    def shuffle_images_position(self):
        """Shuffles image positions using all the content images."""
        if not self.content_images:
            return

        shuffle(self.content_images)
        self.calculate_content_images_position()

    def append_content_image(self, content_image, calc_positions=True):
        self.content_images.append(content_image)
        content_image.pool = self.app.images_pool
        content_image.tier = None

        if calc_positions:
            self.calculate_content_images_position()

        content_image.clean_previous_tier_position()

    def insert_content_image(self, i, content_image):
        self.content_images.insert(i, content_image)
        content_image.pool = self.app.images_pool
        content_image.tier = None
        self.calculate_content_images_position()
        content_image.clean_previous_tier_position()

    def remove_content_image(self, content_image):
        # Update previous tier position of the content image
        content_image.previous_tier = self.app.images_pool
        i = self.app.images_pool.content_images.index(content_image)
        content_image.previous_pos_index = i

        self.content_images.remove(content_image)
        self.calculate_content_images_position()
        content_image.pool = None
