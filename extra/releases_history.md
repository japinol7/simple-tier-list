# Release History

## v0.1.0

### New Features and Improvements

* **Pool Isolation Mode:** Add an action/shortcut to hide all tiers (`S`–`E`) and expand the `Pool` across the canvas, reusing row scrolling (`Page Up`, `Page Down`, `Home`, `End`) for large unranked queues.
* **Reset Thumbnails (Main Menu):** Add a Main Menu maintenance option to clear `save_data/save_data/images/thumbnails/` for the active working tier list so corrupted cached thumbnails regenerate cleanly on level load.
* **Periodic Auto Quick-Save:** Automatically write `items_not_initial.json` in the background every few minutes during active sessions to protect against unexpected crashes or power loss.
* **Delete Selected Image (with Confirmation):** Add an in-app action with a confirmation prompt to permanently delete a selected item, its image, and its cached thumbnail from the working project.
* **Quick Backup:** Add quick backup of main data files inside the directory `save_data/save_data/backup/` before performing a quick save.
* **Restore Last Backup Data:** Add a menu action to restore last backup data for troubleshooting when something goes wrong while saving the tier state data. Proposed menu action: `Main Menu -> Actions, more actions -> Restore Last Backup Data`.
* **Add keyboard shortcuts to toggle tier isolation:** Add keyboard shortcuts to toggle tier isolation: s, a, b, c, d, e, z (pool).
* **Move All Images from a Tier to the Pool:** Add a menu option to move all frame images from a tier to the pool. Also, add a menu option to move all frame images from all tiers to the pool.
* **Move All Images from the Archive to the Pool:** Add a menu option to move all frame images from the archive to the pool. This action will unhide all the hidden images.
* Add menu options to move all frame images from all tiers, a tier, the pool or the archive to a tier, the pool or the archive.
* **Improve Image Filtering with Start/End Text Matching:**
  * Allow prefixing a search term with `^^` to match filenames that start with the specified text.
  * Allow appending `$$` to a search term to match filenames that end with the specified text.
* **Improve Image Scrolling in Isolated Tier/Poll mode:**
  * When an isolated tier or the Pool contains more images than fit on screen, navigate its rows with the mouse wheel or keyboard. The mouse wheel and `Up` / `Down` move one row at a time; `Page Up` / `Page Down` move six rows at a time; `Home` and `End` jump to the beginning and end.

<br>

## v0.0.1

### New Features and Improvements

* **Initial basic implementation.**
* **SABCDE + X + Pool Architecture:** Six ranked tiers (`S`–`E`), a bottom staging `Pool`, and a hidden archive layer (`X`).
* **Tier Isolation & Row Scrolling:** Right-click any tier header to isolate it and scroll through large collections (84+ items) using `Page Up`, `Page Down`, `Home`, and `End`.
* **In-App Search & Filtering:** Filter items by filename across the Pool, active tiers, or hidden layer `X`.
* **Image Zoom & Docking:** Right-click to inspect items with left, right, or cursor-floating preview modes.
* **Self-Contained Project Saves & Fallbacks:** Automatic thumbnail caching, fallback placeholder handling (`frame_image_not_available.jpg`), auto quick-save on returning to the Main Menu, and full directory backups.

.
