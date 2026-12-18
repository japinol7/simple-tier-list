"""Module base level."""
__author__ = 'Joan A. Pinol  (japinol)'

import os

import pygame as pg

from tierlist.config.constants import (
    N_LEVELS,
    FRAME_IMAGES_MAX,
    TIER_ARCHIVED_NAME,
    )
from tierlist.clean_new_app import clean_data
from tierlist.config.settings import Settings
from tierlist.models.actors.items import (
    ClockTimerA,
    ContentTier,
    FrameImage,
    ImagesPool,
    Tier,
    )
from tierlist.resources import Resource
from tierlist.models.actors.actor_types import ActorType
from tierlist.handle_sprite_selector import select_frame_image
from tierlist.tools.logger.logger import log
from tierlist.tools.utils.utils import get_image_file_names_in_dir


class LevelException(Exception):
    pass


class Level:
    """Represents a base level.
    It is not intended to be instantiated.
    """

    def __init__(self, id_, app, name=None):
        self.id = id_
        self.name = name or str(self.id)
        self.app = app
        self.user = app.user
        self.completed = False
        self.all_sprites = pg.sprite.Group()
        self.items = pg.sprite.Group()
        self.tiers = pg.sprite.Group()
        self.tiers_all = pg.sprite.Group()
        self.content_tiers = pg.sprite.Group()
        self.content_tiers_all = pg.sprite.Group()
        self.frame_images = pg.sprite.Group()
        self.frame_images_all = pg.sprite.Group()
        self.zoom_images = pg.sprite.Group()
        self.images_pools = pg.sprite.Group()
        self.images_pools_all = pg.sprite.Group()
        self.tier_archive = None
        self.content_tier_archive = None
        self.frame_image_names = {}
        self.frame_image_names_lower = {}
        self.tiers_names = {}
        self.pg_keyboard_to_tiers_map = {}

        self._add_actors()

    def _add_actors(self):
        self._add_tiers()
        self._add_pool_of_images()

        self._add_actors_hook()
        self._sprites_all_add()

    def _add_tiers(self):
        pos_y = 45
        for i in range(1, 8):
            content_tier = ContentTier(
                192, pos_y, self.app, num=i)

            tier = Tier(
                0, pos_y, self.app, num=i,
                content_tier=content_tier)

            if content_tier.archive:
                self.content_tier_archive = content_tier
                self.tier_archive = tier
            else:
                self.content_tiers.add([content_tier])
                self.tiers.add([tier])

            pos_y += 190

    def _add_pool_of_images(self):
        self.app.images_pool = ImagesPool(0, 1200, self.app)
        self.images_pools.add([self.app.images_pool])

    def _add_actors_hook(self):
        pass

    def _sprites_all_add(self):
        self.tiers_all.add(self.tiers)
        self.all_sprites.add(self.tiers)

        for sprite in self.tiers:
            self.tiers_names[sprite.name] = sprite

        self.pg_keyboard_to_tiers_map[pg.K_s] = self.tiers_names['S']
        self.pg_keyboard_to_tiers_map[pg.K_a] = self.tiers_names['A']
        self.pg_keyboard_to_tiers_map[pg.K_b] = self.tiers_names['B']
        self.pg_keyboard_to_tiers_map[pg.K_c] = self.tiers_names['C']
        self.pg_keyboard_to_tiers_map[pg.K_d] = self.tiers_names['D']
        self.pg_keyboard_to_tiers_map[pg.K_e] = self.tiers_names['E']

        self.content_tiers_all.add(self.content_tiers)
        self.all_sprites.add(self.content_tiers)

        self.images_pools_all.add(self.images_pools)
        self.all_sprites.add(self.images_pools)

    def update(self):
        self.all_sprites.update()

        if self.completed:
            for clock in self.app.clock_sprites:
                clock.kill_hook()

    def draw(self):
        screen = self.app.screen
        screen.blit(Resource.images['background'], (0, 0))

        if self.app.selected_im_content:
            self.app.screen.fill(
                pg.Color(29, 29, 29), pg.Rect(192, 45, 2420, 1400))
            if self.app.selected_im_content.is_pool:
                self.app.selected_im_content.draw_head()

        screen.blit(
            Resource.images['help_key'],
            (Settings.help_key_pos[0], Settings.help_key_pos[1]))

        self.tiers.draw(screen)
        for sprite in self.tiers:
            sprite.draw_name()

        self.content_tiers.draw(screen)
        self.frame_images.draw(screen)
        self.zoom_images.draw(screen)

    def set_no_tiers_in_group(self):
        self.tiers.empty()
        self.content_tiers.empty()
        self.images_pools.empty()
        self.frame_images.empty()

    def set_only_one_tier_in_screen(self, tier):
        app = self.app
        app.is_debug and log.debug(
            f"Set only one tier in the screen: {tier.name}")

        app.selected_im_content = tier.content_tier
        app.set_key_repeat_according_tier_mode()

        self.set_no_tiers_in_group()
        self.tiers.add([tier])
        app.sel_im_content_page = 0

        for im in self.frame_images_all:
            if im.tier and im.tier.name == tier.name:
                self.frame_images.add(im)

        tier.content_tier.calculate_content_images_position()

        if app.selected_image:
            self.frame_images.add(app.selected_image)

        # Deactivate GUI elements
        app.screen_pause.ui_in_app \
            .set_items_active_state_based_on_im_content(False)

    def set_only_pool_in_screen(self):
        app = self.app
        app.is_debug and log.debug("Set only the pool in the screen.")
        app.images_pool.is_full_canvas = True

        app.selected_im_content = app.images_pool
        app.set_key_repeat_according_tier_mode()

        self.set_no_tiers_in_group()
        self.images_pools.add(self.images_pools_all)

        app.sel_im_content_page = 0

        for im in app.images_pool.content_images:
            self.frame_images.add(im)

        app.images_pool.calculate_content_images_position()

        if app.selected_image:
            self.frame_images.add(app.selected_image)

        # Deactivate GUI elements
        app.screen_pause.ui_in_app \
            .set_items_active_state_based_on_im_content(False)

    def reset_tiers_and_pool_in_screen(self):
        app = self.app
        app.is_debug and log.debug(
            "Reset tiers group to its normal state. "
            "All tiers will be rendered in the screen.")

        self.tiers.add(self.tiers_all)
        self.content_tiers.add(self.content_tiers_all)
        self.frame_images.add(self.frame_images_all)
        self.images_pools.add(self.images_pools_all)

        app.set_key_repeat_according_tier_mode()
        app.selected_im_content = None
        app.sel_im_content_page = 0
        app.images_pool.is_full_canvas = False

        selected_image = app.selected_image
        is_zoom_image = len(self.zoom_images) > 0

        if selected_image:
            app.restore_selected_image_last_tier_if_needed()

        for content_tier in self.content_tiers_all:
            content_tier.calculate_content_images_position()

        app.images_pool.calculate_content_images_position()

        if selected_image:
            select_frame_image(selected_image, self.app)
            if is_zoom_image:
                app.level.zoom_images.add(app.zoom_image)

        # Activate GUI elements
        app.screen_pause.ui_in_app \
            .set_items_active_state_based_on_im_content(True)

    def move_all_images_from_all_tiers_to_pool(self):
        app = self.app
        app.is_debug and log.debug(
            "Moving all items from all tiers to the pool.")

        for tier in self.tiers_all:
            for item in tier.content_tier.content_images:
                app.images_pool.append_content_image(
                    item, calc_positions=False)

            tier.content_tier.content_images.clear()

        app.images_pool.calculate_content_images_position()

    def move_archive_items_to_pool(self):
        app = self.app
        app.is_debug and log.debug(
            "Moving all images from the archive to the pool.")

        for item in self.tier_archive.content_tier.content_images:
            app.level.frame_images_all.add([item])
            app.level.frame_images.add([item])
            app.images_pool.append_content_image(
                item, calc_positions=False)

        self.tier_archive.content_tier.content_images.clear()

        app.images_pool.calculate_content_images_position()

    def move_tier_items_to_archive(self, tier_name):
        if not tier_name:
            return

        app = self.app
        app.is_debug and log.debug(
            "Moving all images from the selected tier to the archive.")

        tier = self.tiers_names[tier_name]

        for item in tier.content_tier.content_images:
            self.tier_archive.content_tier.append_content_image(
                item, calc_positions=False)
            item.kill()

        tier.content_tier.content_images.clear()

        self.tier_archive.content_tier.calculate_content_images_position()

    def move_pool_items_to_archive(self):
        app = self.app
        app.is_debug and log.debug(
            "Moving all images from the pool to the archive.")

        for item in app.images_pool.content_images:
            self.tier_archive.content_tier.append_content_image(
                item, calc_positions=False)
            item.kill()

        app.images_pool.content_images.clear()

        self.tier_archive.content_tier.calculate_content_images_position()

    def move_archive_items_to_tier(self, tier_name):
        if not tier_name:
            return

        app = self.app
        app.is_debug and log.debug(
            "Moving all images from the archive to the selected tier.")

        tier = self.tiers_names[tier_name]

        for item in self.tier_archive.content_tier.content_images:
            app.level.frame_images_all.add([item])
            app.level.frame_images.add([item])
            tier.content_tier.append_content_image(
                item, calc_positions=False)

        self.tier_archive.content_tier.content_images.clear()

        tier.content_tier.calculate_content_images_position()

    def move_pool_items_to_tier(self, tier_name):
        if not tier_name:
            return

        app = self.app
        app.is_debug and log.debug(
            "Moving all images from the pool to the selected tier.")

        tier = self.tiers_names[tier_name]

        for item in app.images_pool.content_images:
            tier.content_tier.append_content_image(
                item, calc_positions=False)

        app.images_pool.content_images.clear()

        tier.content_tier.calculate_content_images_position()

    def move_tier_items_to_pool(self, tier_name):
        if not tier_name:
            return

        app = self.app
        app.is_debug and log.debug(
            "Moving all images from the selected tier to the pool.")

        tier = self.tiers_names[tier_name]

        for item in tier.content_tier.content_images:
            app.images_pool.append_content_image(
                item, calc_positions=False)

        tier.content_tier.content_images.clear()

        app.images_pool.calculate_content_images_position()


    def add_actors(self, actors):
        for actor in actors:
            self.app.is_log_debug and log.debug(
                f"Add actor {actor.id} to level {self.id}")

            if actor.type == ActorType.FRAME_IMAGE:
                self.all_sprites.add(actor)
                self.items.add(actor)
                self.frame_images.add(actor)
                self.frame_images_all.add(actor)
                self.frame_image_names[actor.name] = actor
                self.frame_image_names_lower[actor.im_name_short_lower] = actor

                if actor.tier and actor.tier.name == TIER_ARCHIVED_NAME:
                    actor.kill()

    def add_clock_timer(
            self, dx=0, dy=0, time_in_secs=10, name=None,
            owner=None, x_centered=True, y_on_top=True
        ):
        self.app.clock_sprites.add([
            ClockTimerA(
                dx, dy, self.app, time_in_secs=time_in_secs,
                owner=owner, x_centered=x_centered, y_on_top=y_on_top)
            ])

    @staticmethod
    def add_frame_images_from_directory(app, directory_path):
        file_names = []
        if os.path.isdir(directory_path):
            file_names = get_image_file_names_in_dir(directory_path)

        im_count = len(app.level.frame_images_all)
        items = []
        for file_name in file_names:
            if im_count >= FRAME_IMAGES_MAX:
                log.warning(
                    f"Max limit of {FRAME_IMAGES_MAX} items exceeded. "
                    "Further items will be ignored.")
                break
            if file_name in app.level.frame_image_names:
                continue

            im_count += 1
            app.is_log_debug and log.debug(
                f"Add new image that is not in the saved file: {file_name}")

            try:
                item = FrameImage(0, -500, app, name=file_name)
            except Exception as e:
                log.warning(
                    "Error while creating frame image from file: "
                    "%s. %s", file_name or '', e)
                continue

            app.images_pool.append_content_image(
                item, calc_positions=False)
            items.append(item)

        app.images_pool.calculate_content_images_position()
        app.level.add_actors(items)

    @staticmethod
    def factory(levels_module, app):
        return [
            getattr(levels_module, f"Level{level_id}")(level_id, app)
            for level_id in range(1, N_LEVELS + 1)]

    @staticmethod
    def hide_selected_image(app):
        if not app.selected_image:
            return

        app.selected_image.kill()
        app.level.content_tier_archive.append_content_image(
            app.selected_image)

        app.selected_image = None
        app.user.stats['im_selected_name'] = ''
        app.level.zoom_images.empty()
        app.is_selector_visible = True

    @staticmethod
    def unhide_image(frame_image, app):
        app.level.frame_images_all.add([frame_image])
        app.level.frame_images.add([frame_image])

    @staticmethod
    def clean_data(app):
        clean_data()
        del app.level
        del app.levels
