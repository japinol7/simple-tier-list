"""Module actor_types."""
__author__ = 'Joan A. Pinol  (japinol)'

from enum import Enum


class ActorBaseType(Enum):
    NONE = 0
    ITEM = 1
    TEXT_MSG = 2
    SELECTOR = 11


class ActorCategoryType(Enum):
    NONE = 0
    CLOCK = 1
    TIER = 2
    CONTENT_TIER = 3
    IMAGES_POOL = 4
    FRAME_IMAGE = 5
    ZOOM_IMAGE = 6
    TEXT_MSG = 7
    SELECTOR = 11


class ActorType(Enum):
    NONE = 0
    # Tiers
    TIER_01 = 1
    TIER_02 = 2
    TIER_03 = 3
    TIER_04 = 4
    TIER_05 = 5
    TIER_06 = 6
    TIER_07 = 7
    TIER_08 = 8
    CONTENT_TIER = 11
    IMAGES_POOL = 12
    # Clocks
    CLOCK_A = 17
    # Clock Counters
    CLOCK_TIMER_A = 21
    CLOCK_STOPWATCH_A = 22
    # Text Messages
    TEXT_MSG_ABS = 31
    TEXT_MSG_SELECTOR = 32
    TEXT_MSG_ACTOR = 33
    # Selectors
    SELECTOR_A = 41
    # Frame images
    FRAME_IMAGE = 101
    ZOOM_IMAGE = 102
