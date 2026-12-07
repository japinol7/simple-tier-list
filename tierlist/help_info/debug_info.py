"""Module debug_info."""
__author__ = 'Joan A. Pinol  (japinol)'


class DebugInfo:

    def __init__(self, app):
        self.app = app

    @staticmethod
    def print_help_keys():
        print("  ^ numpad_divide: \t toggle debug logging level\n")
