"""Module help_info."""
__author__ = 'Joan A. Pinol  (japinol)'


class HelpInfo:
    """Manages information used for help."""

    @staticmethod
    def print_help_keys():
        print("  F1: \t show a help screen while running the program\n"
              "  ^d: \t toggle tier list menu\n"
              " ESC: exit app\n"
              "  Alt + Enter: change full screen / normal screen mode\n"
              "  r:    When an image is selected, r will reset its last position\n"
              "        if it was in a tier\n"
              "  f / ^f: Quick menu access, same as: ^d --> Find images --> Filter\n"
              "  > :   Set zoom image position to the right of the screen (default value)\n"
              "  < :   Set zoom image position to the left of the screen\n"
              "  ^ < : Set zoom image floating in the position of the cursor\n"
              "  ^h: \t shows this short help\n"
              )
