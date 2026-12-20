"""Module navigate_isolated_content."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg

from tierlist.config.constants import (
    PAGE_IMAGES_PER_ROW,
    PAGE_VISIBLE_ROWS,
    )


def navigate_isolated_content(app, key=None, rows=0):
    if not app.selected_im_content:
        return

    total_images = len(app.selected_im_content.content_images)
    visible_images = PAGE_IMAGES_PER_ROW * PAGE_VISIBLE_ROWS

    max_row = max(
        0,
        (total_images - visible_images + PAGE_IMAGES_PER_ROW - 1)
        // PAGE_IMAGES_PER_ROW)

    if key == pg.K_UP:
        rows = -1
    elif key == pg.K_DOWN:
        rows = 1
    elif key == pg.K_PAGEUP:
        rows = -6
    elif key == pg.K_PAGEDOWN:
        rows = 6
    elif key == pg.K_HOME:
        app.sel_im_content_page = 0
    elif key == pg.K_END:
        app.sel_im_content_page = max_row

    app.sel_im_content_page = max(
        0,
        min(app.sel_im_content_page + rows, max_row))
