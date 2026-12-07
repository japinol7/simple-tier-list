"""Module zoom_images."""
__author__ = 'Joan A. Pinol  (japinol)'

import os

import pygame as pg

from tierlist.config.constants import (
    BM_ZOOM_IMAGES_FOLDER,
    BM_FRAME_IMAGE_NOT_AVAILABLE_FILE,
    IM_ZOOM_SIZE,
    )
from tierlist.config.settings import Settings
from tierlist.persistence.persistence_settings import PERSISTENCE_PATH_DEFAULT
from tierlist.models.actors.actor_types import (
    ActorCategoryType,
    ActorType,
    )
from tierlist.models.actors.actors import ActorItem, Actor
from tierlist.models.stats import Stats
from tierlist.tools.utils.utils import Size
from tierlist.tools.logger.logger import log


class ZoomImage(ActorItem):
    """Represents a zoom image."""

    def __init__(self, x, y, app, num=0, name=None, owner=None):
        self.file_folder = BM_ZOOM_IMAGES_FOLDER
        self.file_name_key = 'im_zoom_images'
        self.owner = owner or app.user
        self.images_sprite_no = 1
        self.category_type = ActorCategoryType.ZOOM_IMAGE
        self.num = num
        self.file_mid_prefix = '01'
        self.type = ActorType.ZOOM_IMAGE
        self.transparency_alpha = True
        self.stats = Stats()
        self.size = Size(IM_ZOOM_SIZE, IM_ZOOM_SIZE)
        self.fixed_position = '>'
        self.image_blank = None
        self.tier = None
        self.pool = None

        super().__init__(x, y, app, name=name)

    def get_sprite_images_key(self):
        return f"ZOOM_IM_{self.num:03}"

    def init_after_load_sprites_hook(self):
        orig_im = pg.transform.smoothscale(
            Actor.sprite_images[self.sprite_images_key][0], self.size)
        Actor.sprite_images[self.sprite_images_key] = orig_im, [orig_im]

        self.image_blank = orig_im.copy()

    def update(self):
        if not self.fixed_position:
            self.rect.x = self.app.mouse_pos[0] - self.size[0] // 2
            self.rect.y = self.app.mouse_pos[1] - self.size[1] // 2
        elif self.fixed_position == '<':
            self.rect.x, self.rect.y = Settings.zoom_image_on_left
        else:
            self.rect.x, self.rect.y = Settings.zoom_image_on_right

        self.update_sprite_image()

    def generate_zoom_image(self, name):
        self.name = name

        orig_im = pg.transform.smoothscale(
            Actor.sprite_images[self.sprite_images_key][0], self.size)
        orig_im.blit(self.image_blank)

        file_path = os.path.join(
            PERSISTENCE_PATH_DEFAULT, 'images', self.name)

        try:
            im = pg.image.load(file_path).convert()
        except Exception as e:
            log.warning(
                "Error while creating zoom image from file: "
                "%s. %s", file_path or '', e)
            im = pg.image.load(BM_FRAME_IMAGE_NOT_AVAILABLE_FILE).convert()

        im_size = im.get_size()
        if im_size[0] < im_size[1]:
            new_im_size = Size(
                round(self.size.w * im_size[0] / im_size[1]),
                self.size.h)
        else:
            new_im_size = Size(
                self.size.w - 10,
                round(self.size.h * im_size[1] / im_size[0]))

        im = pg.transform.smoothscale(im, new_im_size)
        self.rect.x = 15 + (15 + self.size.w) * (self.num - 1) if self.num != 1 else 17
        self.rect.w, self.rect.h = self.size.w, self.size.h

        orig_im.blit(
            im,
            ((self.size.w - new_im_size.w) // 2,
             (self.size.h - new_im_size.h) // 2))

        Actor.sprite_images[self.sprite_images_key] = orig_im, [orig_im]
