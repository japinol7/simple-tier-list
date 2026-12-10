"""Module app_entry_point."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.tools.logger.logger import log


def handle_sprite_selector(app, mouse_r_btn=False):
    if app.selected_image:
        app.level.zoom_images.empty()
        app.is_selector_visible = True

    sprite = app.selector_sprite.get_pointed_sprite(
        group=app.level.frame_images,
        exclude_sprite_id=app.selected_image and app.selected_image.id or None)

    # Handle when the user clicks on a frame
    if select_frame_image(sprite, app):
        return

    # Handle when the user clicks on a content tier
    sprite = app.selector_sprite.get_pointed_sprite(
        group=app.level.content_tiers)
    if sprite and app.selected_image \
            and len(sprite.content_images) < sprite.max_content_images_on_screen:
        app.is_log_debug and log.debug(
            f"Append sprite {app.selected_image.id} to tier: {sprite.name}")
        sprite.append_content_image(app.selected_image)
        app.selected_image = None
        app.user.stats['im_selected_name'] = ''
        return

    # Handle when the user clicks on a tier head
    sprite = app.selector_sprite.get_pointed_sprite(
        group=app.level.tiers)
    if sprite and app.selected_image:
        app.is_log_debug and log.debug(
            f"Append sprite {app.selected_image.id} to tier head: {sprite.name}")
        sprite.content_tier.append_content_image(app.selected_image)
        app.selected_image = None
        app.user.stats['im_selected_name'] = ''
        return
    # Handle when the user clicks on a tier head with the mouse right button
    if sprite and mouse_r_btn and app.selected_im_content == sprite.content_tier:
        app.level.reset_tiers_and_pool_in_screen()
        return
    elif sprite and mouse_r_btn:
        app.selected_im_content = sprite.content_tier
        app.level.set_only_one_tier_in_screen(sprite)
        return

    # Handle when the user clicks on the pool of images
    sprite = app.selector_sprite.get_pointed_sprite(
        group=app.level.images_pools)
    if sprite and app.selected_image:
        app.is_log_debug and log.debug(
            f"Append sprite {app.selected_image.id} to pool: {sprite.id}")
        sprite.append_content_image(app.selected_image)
        app.selected_image = None
        app.user.stats['im_selected_name'] = ''
        return
    # Handle when the user clicks on the pool with the mouse right button
    if sprite and mouse_r_btn and app.images_pool.is_full_canvas:
        app.selected_im_content = None
        app.level.reset_tiers_and_pool_in_screen()
        return
    elif sprite and mouse_r_btn:
        app.selected_im_content = app.images_pool
        app.level.set_only_pool_in_screen()
        return


def select_frame_image(frame_image, app):
    app.level.zoom_images.empty()

    # Handle when the user clicks on a frame image without having a selected image
    if frame_image and not app.selected_image:
        app.is_log_debug and log.debug(f"Selected sprite: {frame_image.id}")
        if frame_image.tier:
            frame_image.tier.remove_content_image(frame_image)
        if frame_image.pool:
            frame_image.pool.remove_content_image(frame_image)

        app.selected_image = frame_image
        app.user.stats['im_selected_name'] = frame_image.im_name_short
        # Set the frame image rendering position to the front
        app.level.frame_images.remove(frame_image)
        app.level.frame_images.add(frame_image)
        return True

    # Handle when the user clicks on a frame image having already an image selected
    if frame_image and app.selected_image:
        content_collection = frame_image.tier or frame_image.pool or None
        i = content_collection.content_images.index(frame_image)
        content_collection.insert_content_image(i, app.selected_image)

        app.is_log_debug and log.debug(
            f"Insert sprite {app.selected_image.id} to {content_collection.name} "
            f"before sprite: {frame_image.id}")

        app.selected_image = None
        app.user.stats['im_selected_name'] = ''
        return True

    return False


def handle_zoom_selected_sprite(app):
    if not app.selected_image or app.level.zoom_images:
        app.level.zoom_images.empty()
        app.is_selector_visible = True
        return

    app.level.zoom_images.empty()
    app.level.zoom_images.add(app.zoom_image)
    app.is_selector_visible = False
    app.zoom_image.generate_zoom_image(app.selected_image.name)
