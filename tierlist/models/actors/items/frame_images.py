"""Module frame_images."""
__author__ = 'Joan A. Pinol  (japinol)'

import os

import pygame as pg

from tierlist.config.constants import (
    BM_FRAME_IMAGES_FOLDER,
    BM_FRAME_IMAGE_NOT_AVAILABLE_FILE,
    IM_SEL_NAME_SHORT_MAX_LEN,
    IM_NAME_SHORT_LOWER_MAX_LEN,
    IM_SIZE,
    )
from tierlist.persistence.persistence_settings import (
    PERSISTENCE_PATH_IMAGES,
    PERSISTENCE_PATH_THUMBNAILS,
    )
from tierlist.models.actors.actor_types import (
    ActorCategoryType,
    ActorType,
    )
from tierlist.models.actors.actors import ActorItem, Actor
from tierlist.models.stats import Stats
from tierlist.tools.utils.utils import Size
from tierlist.tools.logger.logger import log


class FrameImage(ActorItem):
    """Represents a frame image."""
    next_num = 1

    def __init__(self, x, y, app, name=None, owner=None):
        self.file_folder = BM_FRAME_IMAGES_FOLDER
        self.file_name_key = 'im_frame_images'
        self.owner = owner or app.user
        self.images_sprite_no = 1
        self.category_type = ActorCategoryType.FRAME_IMAGE
        self.num = FrameImage.next_num
        self.im_name_short = name[:IM_SEL_NAME_SHORT_MAX_LEN]
        self.im_name_short_lower = \
            '^^' + name[:IM_NAME_SHORT_LOWER_MAX_LEN].lower() + '$$'
        self.file_mid_prefix = '01'
        self.type = ActorType.FRAME_IMAGE
        self.transparency_alpha = True
        self.stats = Stats()
        self.size = Size(IM_SIZE, IM_SIZE)
        self.previous_tier = None  # Previous tier or pool
        self.previous_pos_index = None
        self.tier = None
        self.pool = None

        FrameImage.next_num += 1

        super().__init__(x, y, app, name=name)

    def get_sprite_images_key(self):
        return f"FRAME_IM_{self.num:03}"

    def clean_previous_tier_position(self):
        self.previous_tier = None
        self.previous_pos_index = None

    def reload_image(self):
        if Actor.sprite_images.get(self.sprite_images_key):
            del Actor.sprite_images[self.sprite_images_key]

        self._load_sprites()
        self.init_after_load_sprites_hook()

    def init_after_load_sprites_hook(self):
        # Add extension to the original filename to easily know
        # the original file extension and to save thumbnails
        # always as jpg files.
        file_path_thumbnail = os.path.join(
            PERSISTENCE_PATH_THUMBNAILS, self.name + '.jpg')

        # Use cached thumbnail if possible
        if os.path.exists(file_path_thumbnail):
            try:
                im = pg.image.load(file_path_thumbnail).convert()
            except Exception as e:
                log.warning(
                    "Error while restoring existing frame image thumbnail "
                    "from file: %s. %s. Falling back to regenerating thumbnail.",
                    file_path_thumbnail or '', e)
            else:
                im_size = im.get_size()
                self.rect.w, self.rect.h = im_size[0], im_size[1]

                Actor.sprite_images[self.sprite_images_key] = im, [im]
                return

        # Generate thumbnail
        orig_im = pg.transform.smoothscale(
            Actor.sprite_images[self.sprite_images_key][0], self.size)

        file_path = os.path.join(PERSISTENCE_PATH_IMAGES, self.name)

        try:
            im = pg.image.load(file_path).convert()
        except Exception as e:
            log.warning(
                "Error while creating frame image from file: "
                "%s. %s", file_path or '', e)
            im = pg.image.load(BM_FRAME_IMAGE_NOT_AVAILABLE_FILE).convert()

        im_size = im.get_size()
        if im_size[0] < im_size[1]:
            new_im_size = Size(
                round(self.size.w * im_size[0] / im_size[1]),
                self.size.h)
        else:
            new_im_size = Size(
                self.size.w,
                round(self.size.h * im_size[1] / im_size[0]))

        im = pg.transform.smoothscale(im, new_im_size)
        self.rect.x = 15 + (15 + self.size.w) * (self.num - 1) if self.num != 1 else 17
        self.rect.w, self.rect.h = self.size.w, self.size.h

        orig_im.blit(im, (
                (self.size.w - new_im_size.w) // 2,
                (self.size.h - new_im_size.h) // 2))

        # Save thumbnail image
        pg.image.save(orig_im, file_path_thumbnail)

        Actor.sprite_images[self.sprite_images_key] = orig_im, [orig_im]

    def update(self):
        if self.app.selected_image and self.app.selected_image.num == self.num:
            self.rect.x = self.app.mouse_pos[0] - self.rect.width // 2
            self.rect.y = self.app.mouse_pos[1] - self.rect.height // 2

        self.update_sprite_image()
