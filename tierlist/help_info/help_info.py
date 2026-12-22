"""Module help_info."""
__author__ = 'Joan A. Pinol  (japinol)'


class HelpInfo:
    """Manages information used for help."""

    @staticmethod
    def print_help_keys():
        print(" F1:    Show a help screen while running the program\n"
              " ESC:   Exit app\n"
              " Alt + Enter: Change full screen / normal screen mode\n"
              " ^d:    Toggle tier list menu\n"
              " s,  a,  b: Toggle the isolation mode of the respecting tier list\n"
              " c,  d,  e: Toggle the isolation mode of the respecting tier list\n"
              " z:     Toggle the isolation mode of the pool\n"
              " r:     When an image is selected, r will reset its last position\n"
              "        if it was in a tier\n"
              " f / ^f: Quick menu access, same as: ^d --> Find images --> Filter\n"
              " > :    Set zoom image position to the right of the screen (default value)\n"
              " < :    Set zoom image position to the left of the screen\n"
              " ^ < :  Set zoom image floating in the position of the cursor\n"
              " ^h:    Show this short help\n")
