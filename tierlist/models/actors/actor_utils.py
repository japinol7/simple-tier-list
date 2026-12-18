"""Module actor_utils."""
__author__ = 'Joan A. Pinol  (japinol)'

import os

from tierlist.config.constants import (
    PAGE_IMAGES_PER_ROW,
    PAGE_VISIBLE_ROWS,
    )

from tierlist.persistence.persistence_settings import (
    PERSISTENCE_PATH_IMAGES,
    PERSISTENCE_PATH_THUMBNAILS,
    PERSISTENCE_UPLOAD_IM_PATH,
    )
from tierlist.models.actors.actors import Actor
from tierlist.models.actors.text_msgs import TextMsg
from tierlist.tools.utils.colors import Color
from tierlist.tools.utils import utils_graphics as libg_jp
from tierlist.tools.utils.utils import (
    copy_file,
    get_image_file_names_in_dir,
    )
from tierlist.tools.logger.logger import log


def draw_content_head_name(content_head):
    ch = content_head

    libg_jp.draw_text_rendered(
        text=ch.name,
        x=ch.rect.x + ch.text_pos.x, y=ch.rect.y + ch.text_pos.y,
        screen=ch.app.screen, color=Color.BLACK)

    libg_jp.draw_text_rendered(
        text=ch.name,
        x=ch.rect.x + ch.text_pos.x + 1, y=ch.rect.y + ch.text_pos.y + 1,
        screen=ch.app.screen, color=Color.BLACK)


def calculate_content_images_position(content_sprite, app):
    cs = content_sprite

    # Calculate positions for the isolated content state
    if app.selected_im_content:
        pos_x, pos_y = 192, 45
        total_images = len(cs.content_images)

        # Grid configuration
        visible_images = PAGE_IMAGES_PER_ROW * PAGE_VISIBLE_ROWS

        # Calculate maximum starting row
        max_row = max(
            0,
            (total_images - visible_images + PAGE_IMAGES_PER_ROW - 1)
            // PAGE_IMAGES_PER_ROW)

        # Clamp current starting row
        app.sel_im_content_page = max(
            0,
            min(app.sel_im_content_page, max_row))

        # Convert starting row into image offset
        offset = app.sel_im_content_page * PAGE_IMAGES_PER_ROW

        # Position visible images
        for i, sprite in enumerate(cs.content_images):
            visible_index = i - offset

            # Hide images outside the visible area
            if visible_index < 0 or visible_index >= visible_images:
                sprite.rect.x = -500
                sprite.rect.y = -500
                continue

            # Calculate row and column
            row = visible_index // PAGE_IMAGES_PER_ROW
            col = visible_index % PAGE_IMAGES_PER_ROW

            sprite.rect.x = pos_x
            sprite.rect.y = pos_y + row * 194

            # Calculate horizontal position
            sprite.rect.x += col * (sprite.rect.w + 18)

        return

    # Calculate positions for normal state
    for i, sprite in enumerate(cs.content_images):
        sprite.rect.x = cs.rect.x + (sprite.rect.w + 18) * i
        sprite.rect.y = cs.rect.y


def load_images(app):
    if app.selected_im_content:
        return

    log.info(f"Upload/copy images from dir:'{PERSISTENCE_UPLOAD_IM_PATH}' "
             f"to: '{PERSISTENCE_PATH_IMAGES}'")

    file_names = get_image_file_names_in_dir(PERSISTENCE_UPLOAD_IM_PATH)

    for file_name in file_names:
        copy_file(
            os.path.join(PERSISTENCE_UPLOAD_IM_PATH, file_name),
            os.path.join(PERSISTENCE_PATH_IMAGES, file_name),
            )

        # Delete thumbnail file
        thumbnails_path = os.path.join(
            PERSISTENCE_PATH_THUMBNAILS, file_name + '.jpg')
        if os.path.exists(thumbnails_path):
            os.remove(thumbnails_path)

    file_names = set(file_names)
    for im in app.level.frame_images_all:
        if not im.name in file_names:
            continue
        im.reload_image()

    app.level.add_frame_images_from_directory(
        app, PERSISTENCE_UPLOAD_IM_PATH)

    app.images_pool.calculate_content_images_position()

    for tier in app.level.content_tiers_all:
        tier.calculate_content_images_position()

    TextMsg.create_abs(
        "Uploading/copying images from directory...", app)


def delete_selected_frame_image(app):
    frame_im = app.selected_image
    app.is_log_debug and log.debug(
        "Delete frame image from the system, including "
        f"its image and thumbnail files: {frame_im.name}")

    frame_im.kill()

    app.selected_image = None
    app.user.stats['im_selected_name'] = ''
    app.level.zoom_images.empty()
    app.is_selector_visible = True

    # Delete thumbnail file
    thumbnails_path = os.path.join(
        PERSISTENCE_PATH_THUMBNAILS, frame_im.name + '.jpg')
    if os.path.exists(thumbnails_path):
        os.remove(thumbnails_path)

    # Delete image file
    image_path = os.path.join(PERSISTENCE_PATH_IMAGES, frame_im.name)
    if os.path.exists(image_path):
        os.remove(image_path)

    # Remove sprite from actor and level caches
    del Actor.sprite_images[frame_im.sprite_images_key]
    del app.level.frame_image_names[frame_im.name]
    del app.level.frame_image_names_lower[frame_im.im_name_short_lower]
