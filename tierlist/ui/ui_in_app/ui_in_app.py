"""Module ui_in_app."""
__author__ = 'Joan A. Pinol  (japinol)'

import pygame as pg
import pygame_gui as pgui

from tierlist.config.constants import (
    ALLOWED_CHARS_ALPHANUM_SPACE,
    IM_NAME_IN_LIST_SUFFIX_LEN,
    TIER_ARCHIVED_NAME,
    UI_Y_SPACE_BETWEEN_BUTTONS,
    UI_MAIN_THEME_FILE,
    )
from tierlist.handle_sprite_selector import select_frame_image
from tierlist.models.actors.text_msgs import TextMsg
from tierlist.models.actors.actor_utils import (
    load_images,
    delete_selected_frame_image,
    )
from tierlist.ui.ui_main_utils.ui_main_utils import (
    clean_general_ui_items,
    create_confirmation_dialog_msg,
    save_app_ui_action,
    quick_save_app_ui_action,
    save_app_directory_ui_action,
    )
from tierlist.tools.logger.logger import log


class UIInApp:
    def __init__(self, app):
        self.app = app
        self.manager = pgui.UIManager(app.size, theme_path=UI_MAIN_THEME_FILE)
        self.items = {}
        self.tiers_action_func = None
        self.frame_images_action_func = None
        self.filter_frame_image_action_func = None
        self.get_frame_image_action_func = None
        self.load_images_action_func = None
        self.save_app_action_func = None
        self.quick_save_app_action_func = None
        self.more_actions_action_func = None

        self.frame_images_filter_text = ''
        self.frame_im_filter_tiers_checkbox = False
        self.frame_im_filter_archive_checkbox = False

        self._add_items()

    def clean_app_data(self):
        self.app = None

    def set_app_data(self, app):
        self.app = app

    def clean_ui_items(self):
        clean_general_ui_items(self)

    def hide_additional_app_items(self):
        if self.items.get('text_message_window'):
            self.items['text_message_window'].hide()
        if self.items.get('error_message_window'):
            self.items['error_message_window'].hide()
        if self.items.get('load_images_confirm_dialog'):
            self.items['load_images_confirm_dialog'].hide()
        if self.items.get('delete_image_confirm_dialog'):
            self.items['delete_image_confirm_dialog'].hide()

        self.items['tier_selection_list'].hide()
        self.items['frame_image_selection_list'].hide()
        self.items['text_entry_line'].hide()
        self.items['frame_image_count_text_box'].hide()
        self.items['filter_on_tiers_checkbox'].hide()
        self.items['filter_only_archive_checkbox'].hide()
        self.items['get_frame_image_button'].hide()
        self.items['filter_frame_image_button'].hide()
        self.items['load_images_ok_button'].hide()
        self.items['save_app_ok_button'].hide()
        self.items['text_entry_line_filename'].hide()
        self.items['delete_selected_image_button'].hide()
        self.items['hide_selected_image_button'].hide()
        self.items['shuffle_pool_images_button'].hide()

        self.frame_images_filter_text = ''
        self.frame_im_filter_tiers_checkbox = False
        self.frame_im_filter_archive_checkbox = False

    def set_items_active_state_based_on_im_content(self, is_active):
        """Sets the active state of UI elements based on the image content mode."""
        load_button = self.items['load_images_ok_button']
        shuffle_button = self.items['shuffle_pool_images_button']

        if is_active:
            load_button.enable()
            shuffle_button.enable()
            return

        load_button.disable()

        if (self.app.selected_im_content
                and not self.app.selected_im_content.is_pool):
            shuffle_button.disable()

    def load_images_run_action(self):
        load_images(self.app)

        self.hide_additional_app_items()
        self.app.screen_pause.done = True

    def delete_selected_image_run_action(self):
        delete_selected_frame_image(self.app)

        self.hide_additional_app_items()
        TextMsg.create_abs("Deleting current selected image...", self.app)
        self.app.screen_pause.done = True

    def _add_items(self):

        def tiers_action():
            self.hide_additional_app_items()
            tiers = [x.name for x in self.app.level.tiers]
            self.items['tier_selection_list'].set_item_list(tiers)
            self.items['tier_selection_list'].show()

        def get_frame_images_from_pool_filtered(filter_):
            return sorted(
                x.im_name_short_lowercase
                for x in self.app.images_pool.content_images
                if not filter_ or filter_ in x.im_name_short_lowercase
                )

        def get_frame_images_from_tiers_filtered(filter_):
            return sorted(
                x.im_name_short_lowercase + ' --> ' + x.tier.name
                for x in self.app.level.frame_images
                if x.tier and (not filter_ or filter_ in x.im_name_short_lowercase)
                )

        def get_frame_images_from_archive_filtered(filter_):
            return sorted(
                x.im_name_short_lowercase + ' --> ' + x.tier.name[0]
                for x in self.app.level.content_tier_archive.content_images
                if x.tier and (not filter_ or filter_ in x.im_name_short_lowercase)
                )

        def get_frame_images_filtered():
            text_filter = self.items['text_entry_line'].get_text().strip().lower()

            if self.items['filter_only_archive_checkbox'].get_state():
                filter_component_name = 'archive'
                frame_images = get_frame_images_from_archive_filtered(text_filter)
            elif self.items['filter_on_tiers_checkbox'].get_state():
                filter_component_name = 'tiers'
                frame_images = get_frame_images_from_tiers_filtered(text_filter)
            else:
                filter_component_name = 'pool'
                frame_images = get_frame_images_from_pool_filtered(text_filter)

            self.items['frame_image_count_text_box'].set_text(
                f"Images in {filter_component_name:5}:  {len(frame_images)}".center(24))

            return frame_images

        def frame_images_action():
            self.hide_additional_app_items()

            frame_images = get_frame_images_filtered()

            self.items['frame_image_selection_list'].set_item_list(frame_images)
            self.items['frame_image_selection_list'].show()
            self.items['frame_image_count_text_box'].show()
            self.items['filter_on_tiers_checkbox'].show()
            self.items['filter_only_archive_checkbox'].show()
            self.items['text_entry_line'].show()
            self.items['text_entry_line'].focus()
            self.items['get_frame_image_button'].show()
            self.items['filter_frame_image_button'].show()

        def continue_app_action():
            self.app.screen_pause.done = True

        def load_images_action():
            self.hide_additional_app_items()
            self.items['load_images_ok_button'].show()

        def load_images_ok_action():
            if self.app.selected_im_content:
                return

            create_confirmation_dialog_msg(
                self, "Are you sure you want to load images "
                      "from the upload_images directory?",
                title="Load images from the upload_images dir",
                action_short_text="Load",
                items_key='load_images_confirm_dialog')

        def save_app_action():
            save_app_ui_action(self)

        def quick_save_app_action():
            quick_save_app_ui_action(self)

        def save_app_directory_action():
            save_app_directory_ui_action(self, persist_app_before_copy=True)

        def filter_frame_image_action():
            # Check whether is necessary to recalculate filter
            item_cb_on_tiers = self.items['filter_on_tiers_checkbox']
            item_cb_archive = self.items['filter_only_archive_checkbox']
            item_text = self.items['text_entry_line']

            if self.frame_images_filter_text == item_text.get_text() \
                    and self.frame_im_filter_tiers_checkbox == item_cb_on_tiers.get_state() \
                    and self.frame_im_filter_archive_checkbox == item_cb_archive.get_state():
                return

            # Recalculate filter
            frame_images = get_frame_images_filtered()
            self.items['frame_image_selection_list'].set_item_list(frame_images)

            # Update fields used to check whether is necessary to recalculate filter
            self.frame_images_filter_text = item_text.get_text()
            self.frame_im_filter_tiers_checkbox = item_cb_on_tiers.get_state()
            self.frame_im_filter_archive_checkbox = item_cb_archive.get_state()

        def get_frame_image_action():
            im_name = self.items['frame_image_selection_list'].get_single_selection()
            if not im_name:
                return

            self.hide_additional_app_items()

            item_cb_on_tiers = self.items['filter_on_tiers_checkbox']
            item_cb_archive = self.items['filter_only_archive_checkbox']

            if item_cb_on_tiers.get_state() or item_cb_archive.get_state():
                im_name = im_name[:-IM_NAME_IN_LIST_SUFFIX_LEN]

            self.app.restore_selected_image_last_tier_if_needed()
            frame_im = self.app.level.frame_image_names_lowercase[im_name]

            if frame_im.tier and frame_im.tier.name == TIER_ARCHIVED_NAME:
                self.app.level.unhide_image(frame_im, self.app)
                select_frame_image(frame_im, self.app)
                frame_im.clean_previous_tier_position()
                continue_app_action()
                return

            select_frame_image(frame_im, self.app)
            continue_app_action()

        def more_actions_action():
            self.hide_additional_app_items()
            self.items['delete_selected_image_button'].show()
            self.items['hide_selected_image_button'].show()
            self.items['shuffle_pool_images_button'].show()

        def delete_selected_image_action():
            if not self.app.selected_image:
                return

            create_confirmation_dialog_msg(
                self, "Are you sure you want to delete the selected image?",
                title="Delete selected image",
                action_short_text="Delete image",
                items_key='delete_image_confirm_dialog')

        def hide_selected_image_action():
            if not self.app.selected_image:
                return

            self.app.level.hide_selected_image(self.app)
            TextMsg.create_abs("Hiding currently selected image...", self.app)
            continue_app_action()

        def shuffle_pool_images_action():
            if not self.app.images_pool.content_images:
                return

            if self.app.selected_im_content \
                    and not self.app.selected_im_content.is_pool:
                return

            self.app.is_debug and log.debug("Shuffling pool images...")

            self.app.images_pool.shuffle_images_position()
            TextMsg.create_abs("Shuffling pool images...", self.app)
            continue_app_action()

        # Set custom actions to be called automatically
        self.tiers_action_func = tiers_action
        self.frame_images_action_func = frame_images_action
        self.filter_frame_image_action_func = filter_frame_image_action
        self.get_frame_image_action_func = get_frame_image_action
        self.load_images_action_func = load_images_action
        self.save_app_action_func = save_app_action
        self.quick_save_app_action_func = quick_save_app_action
        self.more_actions_action_func = more_actions_action

        button_pos_x = 5
        button_pos_y = 446
        button_size = 170, 40

        # Components for: Menu buttons
        self.items['tiers_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Tiers",
            manager=self.manager,
            command=tiers_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['frame_images_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Find images",
            manager=self.manager,
            command=frame_images_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['load_images_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Load images",
            manager=self.manager,
            command=load_images_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['save_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Save full to new dir",
            manager=self.manager,
            command=save_app_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['quick_save_app_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Quick save",
            manager=self.manager,
            command=quick_save_app_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['more_actions_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Actions, more actions",
            manager=self.manager,
            command=more_actions_action,
            )
        button_pos_y += UI_Y_SPACE_BETWEEN_BUTTONS
        self.items['continue_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((button_pos_x, button_pos_y), button_size),
            text="Do continue",
            manager=self.manager,
            command=continue_app_action,
            )

        # Components for: Tier selection list
        self.items['tier_selection_list'] = (pgui.elements.ui_selection_list.
                UISelectionList(
            relative_rect=pg.Rect((206, 454), (220, 275)),
            manager=self.manager,
            item_list=[],
            visible=False,
            ))

        # Components for: Frame image selection list
        self.items['frame_image_selection_list'] = (pgui.elements.ui_selection_list.
                UISelectionList(
            relative_rect=pg.Rect((206, 454), (850, 275)),
            manager=self.manager,
            item_list=[],
            visible=False,
            ))
        self.items['text_entry_line'] = (pgui.elements.ui_text_entry_line.
                UITextEntryLine(
            relative_rect=pg.Rect((1068, 503), (440, 42)),
            manager=self.manager,
            visible=False,
            ))
        self.items['frame_image_count_text_box'] = pgui.elements.UITextBox(
            relative_rect=pg.Rect((1068, 461), (188, 42)),
            html_text="Images count:",
            manager=self.manager,
            plain_text_display_only=True,
            visible=False,
            )
        self.items['filter_on_tiers_checkbox'] = pgui.elements.UICheckBox(
            relative_rect=pg.Rect((1070, 547), (56, 40)),
            text="Filter on tiers",
            manager=self.manager,
            visible=False,
            )
        self.items['filter_only_archive_checkbox'] = pgui.elements.UICheckBox(
            relative_rect=pg.Rect((1070, 590), (56, 40)),
            text="Filter only archive",
            manager=self.manager,
            visible=False,
            )
        self.items['filter_frame_image_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((1070, 633), (188, 40)),
            text="Apply filter",
            manager=self.manager,
            command=filter_frame_image_action,
            visible=False,
            )
        self.items['get_frame_image_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((1070, 676), (188, 40)),
            text="Get Selected",
            manager=self.manager,
            command=get_frame_image_action,
            visible=False,
            )

        # Components for: Load images
        self.items['load_images_ok_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((200, 635), (368, 40)),
            text="Load images from 'upload_images' directory",
            manager=self.manager,
            command=load_images_ok_action,
            visible=False,
            )

        # Components for: Save app data
        self.items['text_entry_line_filename'] = (pgui.elements.ui_text_entry_line.
                UITextEntryLine(
            relative_rect=pg.Rect((205, 580), (390, 42)),
            manager=self.manager,
            visible=False,
            ))
        self.items['text_entry_line_filename'].set_allowed_characters(
            ALLOWED_CHARS_ALPHANUM_SPACE
            )
        self.items['save_app_ok_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((310, 624), (170, 40)),
            text="Save Current Tier List",
            manager=self.manager,
            command=save_app_directory_action,
            visible=False,
            )

        # Components for: More Actions
        self.items['delete_selected_image_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((200, 615), (368, 40)),
            text="Delete selected image",
            manager=self.manager,
            command=delete_selected_image_action,
            visible=False,
            )
        self.items['hide_selected_image_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((200, 660), (368, 40)),
            text="Hide selected image",
            manager=self.manager,
            command=hide_selected_image_action,
            visible=False,
            )
        self.items['shuffle_pool_images_button'] = pgui.elements.UIButton(
            relative_rect=pg.Rect((200, 705), (368, 40)),
            text="Shuffle pool images",
            manager=self.manager,
            command=shuffle_pool_images_action,
            visible=False,
            )
