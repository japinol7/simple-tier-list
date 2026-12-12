"""Module clean_new_app."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.models.actors.actors import Actor
from tierlist.models.actors.items import FrameImage
from tierlist.models.clocks import ClockBase
from tierlist.models.special_effects.light import Light


def clean_data():
    Actor.clean_data()
    FrameImage.next_num = 1
    ClockBase.type_id_count.clear()
    Light.type_id_count.clear()
