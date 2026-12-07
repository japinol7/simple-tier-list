"""Module exceptions."""
__author__ = 'Joan A. Pinol  (japinol)'


class LoadAppException(Exception):
    pass


class LoadAppNoSavedAppDataException(LoadAppException):
    pass


class LoadAppWrongVersionException(Exception):
    pass


class LoadAppPcException(LoadAppException):
    pass


class LoadAppItemsException(LoadAppException):
    pass


class SaveAppException(Exception):
    pass


class SaveAppPcException(SaveAppException):
    pass


class SaveAppItemsException(SaveAppException):
    pass
