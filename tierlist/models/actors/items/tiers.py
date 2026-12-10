"""Module tiers."""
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
from tierlist.models.actors.actor_utils import draw_content_head_name
from tierlist.models.stats import Stats
from tierlist.tools.utils.utils import Size, Point


class Tier(ActorItem):
    """Represents a tier."""

    def __init__(self, x, y, app, num=0, name=None,
                 owner=None, content_tier=None):
        self.file_folder = BM_TIERS_FOLDER
        self.file_name_key = 'im_tiers'
        self.owner = owner or app.user
        self.content_tier = content_tier
        self.images_sprite_no = 1
        self.category_type = ActorCategoryType.TIER
        self.num = num
        self.file_mid_prefix = f"{num:02}"
        self.type = getattr(ActorType, f"TIER_{self.file_mid_prefix}")
        self.stats = Stats()
        self.size = Size(IM_SIZE, IM_SIZE)
        self.text_pos = None
        self.archive = False

        if name is None:
            name = TIER_NUM_NAMES_MAP[num]

        if name == TIER_ARCHIVED_NAME:
            self.archive = True
            self.text_pos = Point(20, self.size.h // 2 - 10)
        else:
            self.text_pos = Point(self.size.w // 2 - 10, self.size.h // 2 - 10)

        super().__init__(x, y, app, name=name)

    def init_after_load_sprites_hook(self):
        im = pg.transform.smoothscale(
            Actor.sprite_images[self.sprite_images_key][0], self.size)
        Actor.sprite_images[self.sprite_images_key] = im, [im]
        self.rect.w, self.rect.h = self.size.w, self.size.h

    def draw_name(self):
        draw_content_head_name(self)
