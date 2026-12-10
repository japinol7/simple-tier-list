"""Module actor_utils."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.tools.utils.colors import Color
from tierlist.tools.utils import utils_graphics as libg_jp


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

    # Calculate positions for the 'full screen' content state
    if app.selected_im_content:
        pos_x, pos_y = 192, 45

        if app.sel_im_content_page < 0:
            app.sel_im_content_page = 0

        # Calculate pagination offset
        if len(cs.content_images) <= 84:
            offset = 0
        else:
            max_page = len(cs.content_images) // 12
            if app.sel_im_content_page > max_page:
                app.sel_im_content_page = max_page
            offset = app.sel_im_content_page * 12

        for i, sprite in enumerate(cs.content_images):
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
    for i, sprite in enumerate(cs.content_images):
        sprite.rect.x = cs.rect.x + (sprite.rect.w + 18) * i
        sprite.rect.y = cs.rect.y
