"""Package persistence.
Persists the app state in some files:

items.json:
  Persists changes to the items defined in each level.
  It only persists items from the levels that the user has visited,
  since levels not visited will not be changed.
  Note that when recovering the saved app, we look up in this file
  just the item ids that are present in the app levels and update
  the items state regarding their attributes on the file.

user.json:
  Persists the User's state.

Notes:
  * We assume that the levels in the app are contiunous in a way that:
    * A level's id is a number. First level's id is: 1.
      * If an app has five levels, their ids should be: 1, 2, 3, 4, 5.
    * The levels in an app are stored in a sequence, starting with 0.
      * If an app has five levels, their position inside the sequence
        would be: 0, 1, 2, 3, 4.
"""
