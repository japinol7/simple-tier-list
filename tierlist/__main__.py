"""Module __main__. Entry point."""
__author__ = 'Joan A. Pinol  (japinol)'

import logging

from argparse import ArgumentParser
import gc
import traceback
import sys

import pygame as pg

from tierlist.config.constants import (
    LOG_START_APP_MSG,
    LOG_END_APP_MSG,
    )
from tierlist.app_entry_point import App
from tierlist.tools.logger import logger
from tierlist.tools.logger.logger import (
    log, LOGGER_FORMAT,
    LOGGER_FORMAT_NO_DATE
    )
from tierlist.screens import ScreenStartApp


def main():
    """Entry point of The Simple Tier List program."""
    # Parse optional arguments from the command line
    parser = ArgumentParser(description="Simple Tier List",
                            prog="tierlist",
                            usage="%(prog)s usage: tierlist [-h] [-f] [-l] [-m] [-n] [-uu] [-d] [-t]")
    parser.add_argument('-f', '--fullscreen', default=False, action='store_true',
                        help='Full screen display activated when starting the app')
    parser.add_argument('-l', '--multiplelogfiles', default=False, action='store_true',
                        help='A log file by app execution, instead of one unique log file')
    parser.add_argument('-m', '--stdoutlog', default=False, action='store_true',
                        help='Print logs to the console along with writing them to the log file')
    parser.add_argument('-n', '--nologdatetime', default=False, action='store_true',
                        help='Logs will not print a datetime')
    parser.add_argument('-u', default=False, action='store_true',
                        help='u option deactivated')
    parser.add_argument('-uu', '--nodisplayscaled', default=False, action='store_true',
                        help='Remove the scaling of the app screen. '
                             'Resolution depends on desktop size and scale graphics. '
                             'Note that Pygame scaled is considered an experimental API '
                             'and is subject to change.')
    parser.add_argument('-d', '--debug', default=None, action='store_true',
                        help='Debug actions when pressing the right key, information and traces')
    parser.add_argument('-t', '--debugtraces', default=None, action='store_true',
                        help='Show debug back traces information when something goes wrong')
    args = parser.parse_args()

    logger_format = LOGGER_FORMAT_NO_DATE if args.nologdatetime else LOGGER_FORMAT
    args.stdoutlog and logger.add_stdout_handler(logger_format)
    logger.add_file_handler(args.multiplelogfiles, logger_format)
    log.setLevel(logging.INFO)

    pg.init()

    log.info(LOG_START_APP_MSG)
    not args.stdoutlog and print(LOG_START_APP_MSG)
    log.info(f"App arguments: {' '.join(sys.argv[1:])}")

    # Multiple apps loop
    while not App.is_exit_app:
        try:
            App.new_app = False
            pg.mouse.set_visible(True)
            app = App(
                is_debug=args.debug, is_full_screen=args.fullscreen,
                no_log_datetime=args.nologdatetime,
                stdout_log=args.stdoutlog,
                is_no_display_scaled=args.nodisplayscaled)
            App.ui_manager.set_app_data(app)
            app.screen_start_app = ScreenStartApp(app)
            while app.is_start_screen:
                app.screen_start_app.start_up()
            if not App.is_exit_app:
                app.start()
                del app.screen_start_app
                del app
                gc.collect()
        except FileNotFoundError as e:
            if args.debugtraces or args.debug:
                traceback.print_tb(e.__traceback__)
            log.critical(f'File not found error: {e}')
            break
        except Exception as e:
            if args.debugtraces or args.debug:
                traceback.print_tb(e.__traceback__)
            log.critical(f'ERROR. Abort execution: {e}')
            not args.stdoutlog and print(f'CRITICAL ERROR. Abort execution: {e}')
            break

    log.info(LOG_END_APP_MSG)
    not args.stdoutlog and print(LOG_END_APP_MSG)
    pg.quit()


if __name__ == '__main__':
    main()
