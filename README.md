## Simple Tier List

A simple tier list manager implemented in Python.

* **Program:** Simple Tier List
* **Version:** 0.1.0
* **Author:** Joan A. Pinol
* **Author Nickname:** japinol
* **Author GitHub:** [japinol7](https://github.com/japinol7)
* **Dependencies:** `pygame-ce`, `pygame-gui`
* **Python Version:** 3.15 or greater
* Tested on Ubuntu 26.04 LTS
---

### Licenses

> **(c) Joan A. Pinol 2024, 2026, 2027.**  
> The source code for this program is licensed under the **MIT License**.  
> Note that the artwork, music, and sound effects are not covered under the MIT License and may not be repurposed, redistributed, modified, or used in any other way than playback during execution of the original app.  
>
> For more details, see:
> * `LICENSE.txt`
> * `LICENSE_ARTWORK.txt`

---

## Key Features

* **SABCDE + X + Pool System:** Rank items across six standard tiers, keep unranked items in the bottom **Pool**, or move items to the archive layer **X** to hide them without deleting them.
* **Built-in Search & Filtering:** Search your Pool, active tiers, or hidden archive by filename, with instant filtering and one-click selection.
  * Prefix a search term with `^^` to match filenames that start with the specified text.
  * Append `$$` to a search term to match filenames that end with the specified text.
* **Tier and Pool Isolation & Scrolling:** Isolate individual tiers on screen by right-clicking their headers, making it easier to navigate large collections (84+ items per tier). You can also isolate the Pool by right-clicking an empty area within it.
  * Use the following keyboard shortcuts to toggle isolation: `s`, `a`, `b`, `c`, `d`, `e` (tiers) and `z` (Pool).
  * When an isolated tier or the Pool contains more images than fit on screen, navigate its rows with the mouse wheel or keyboard. The mouse wheel and `Up` / `Down` move one row at a time; `Page Up` / `Page Down` move six rows at a time; `Home` and `End` jump to the beginning and end.
* **Quick Image Inspection:** Right-click any item to zoom in and inspect it. Use keyboard shortcuts to dock the preview on the left or right, or display it as a floating window at your cursor.
* **Self-Contained Project Saves:** Export complete tier lists, including images and thumbnails, into named directories. You can also save your progress at any time using Quick Save.
* **Periodic Auto Quick-Save:** Automatically save main data files (such as `items_not_initial.json`) in the background every 3 minutes during active sessions.
  * Auto Quick-Saves are temporarily paused while the menu overlay or help screen is open. If a save becomes due during this time, it will be triggered as soon as they are closed. 
  * Returning to the Main Menu also triggers a Quick Save and a backup.
* **Automatic Quick Backups:** Before each Quick Save, automatically back up the main data files to `save_data/save_data/backup/`.
  * Restore the most recent backup using `Main Menu -> Actions, more actions -> Restore Last Backup Data`.
* **Reset Thumbnails:** Clear cached thumbnails for the active tier list from `save_data/save_data/images/thumbnails/`. This forces corrupted or outdated thumbnails to be regenerated when the next session starts.
  * Menu action: `Main Menu -> Actions, more actions -> Reset Thumbnails`.
---

## Screenshots

<img src="screenshots/screenshot1.png" alt="Screenshot 1 - Tier list board" />
<br /><br />

<img src="screenshots/screenshot2.png" alt="Screenshot 2 - In-app F1 quick help screen" />
<br /><br />

*Tier list board, unranked items in the bottom pool, selected image zoomed on the right, and the in-app Find Images filter overlay active.*

<img src="screenshots/screenshot3.png" alt="Screenshot 3 - Tier list board and pool search overlay menu" />
<br /><br />

*Tier list board with only one tier list active (by pressing right mouse button on a tier head)*

<img src="screenshots/screenshot4.png" alt="Screenshot 4 - Tier list board and pool search overlay menu" />
<br /><br />

*Tier list board, and unranked items in the bottom pool.*

<img src="screenshots/screenshot5.png" alt="Screenshot 5 - Tier list board and pool search overlay menu" />
<br /><br />

*Tier list board, unranked items in the bottom pool, selected image zoomed on the right, and the in-app Find Images filter overlay active.*

<img src="screenshots/screenshot6.png" alt="Screenshot 6 - Tier list board and pool search overlay menu" />
<br /><br />

*Tier list board, and unranked items in the bottom pool.*

<img src="screenshots/screenshot7.png" alt="Screenshot 7 - Tier list board and pool search overlay menu" />

*Tier list board, unranked items in the bottom pool, selected image zoomed on the right, and the in-app Find Images filter overlay active.*

<img src="screenshots/screenshot8.png" alt="Screenshot 8 - Tier list board and pool search overlay menu" />

---

## Minimal User Guide

### Roles and Semantics

* **Tiers (`S`, `A`, `B`, `C`, `D`, `E`):**
  * **Proposed ranking system:**
    * **S:** Masterpiece, superior excellence.
    * **A:** Excellent.
    * **B:** Notable, solid, very good.
    * **C:** Average, good enough.
    * **D:** Below average.
    * **E:** Not good.
* **Pool (Staging Area):**
  * Located at the bottom of the screen; holds unranked items waiting to be classified (stored as `"tier": ""` in save files).
* **Hidden Archive Tier Layer (`X`):**
  * Excludes and hides items from the main board without permanently deleting them (stored as `"tier": "X"` in save files).

### Supported Image Formats

When importing images from `upload_images/`, the application scans top-level files (case-insensitive) for the following extensions:

* **JPEG:** `.jpg`, `.jpeg`
* **PNG:** `.png`
* **WebP:** `.webp`
* **GIF:** `.gif`
* **BMP:** `.bmp`
* **TIFF:** `.tif`, `.tiff`

> **Note:** Subdirectories inside `upload_images/` are ignored during import.

---

## Controls & Shortcuts

### Global Keyboard Keys

| Key | Action |
| :--- | :--- |
| `F1` | Toggle the help screen |
| `ESC` | Exit the program |
| `Alt + Enter` | Toggle full-screen mode |
| `Ctrl + d` (`^d`) | Toggle the tier list menu |

### Mouse Buttons (Tier List Screen Only — Not in Menu)

* **Left-click on image:** Select the image (if none is selected), or place the selected image at that position.
  * If the selected image is zoomed, performing a left-click anywhere will retore the selected image to its last position (pool or tier). This is the same action as pressing `r`.
* **Right-click on image:** Select and zoom the image (if none is selected), or toggle zoom on the currently selected image.
* **Left-click on tier header:** Append the selected image to the end of that tier.
* **Right-click on tier header:** Isolate this tier on the screen (other tiers and the pool will be hidden). When the isolated tier has more images that can fit the screen, you can scroll through rows using `Page Up`, `Page Down`, `Home`, and `End`.
* **Left-click on pool:** Append the selected image to the end of the pool.
* **Mouse wheel:** When an isolated tier or the Pool contains more images than fit on screen, navigate its rows with the mouse wheel.

> **Note:** Similar mouse actions apply to both tier contents and the pool.

### Keyboard Keys (Tier List Screen Only — Not in Menu)

| Key | Action |
| :--- | :--- |
| `s`, `a`, `b` | Toggle the isolation mode of the respecting tier list |
| `c`, `d`, `e` | Toggle the isolation mode of the respecting tier list |
| `z` | Toggle the isolation mode of the pool |
| `r` | Restore the selected image to its previous position (if it was in a tier) |
| `f` / `Ctrl + f` | Quick menu access (same as `^d` → *Find images* → *Filter*) |
| `>` | Set the zoomed image position to the right side of the screen (default) |
| `<` | Set the zoomed image position to the left side of the screen |
| `Ctrl + <` | Set the zoomed image to float at the cursor position |

### Keyboard Controls — Tier Isolation Mode Only

Available on the Tier List screen when an isolated tier or Pool contains 84 or more images. These controls are not available in the menu.

| Key | Action |
| :--- | :--- |
| `Up` / `Down` | Scroll an isolated tier or Pool up / down by one row |
| `Page Up` / `Page Down` | Scroll an isolated tier or Pool up / down by six rows |
| `Home` / `End` | Jump to the beginning / end of an isolated tier or Pool |

### Keyboard Keys (Inside the Tier List Menu)

| Key | Action |
| :--- | :--- |
| `Ctrl + f` (`^f`) | Open *Find images* and apply filter |
| `Ctrl + t` (`^t`) | Open *Tiers* (show list of currently visible tiers) |
| `Ctrl + l` (`^l`) | Open *Load images* (import images from the `upload_images` directory) |
| `Ctrl + s` (`^s`) | Open *Save full to new dir* (save the working tier list to a new directory) |
| `Ctrl + q` (`^q`) | Trigger *Quick save* (save tier list data to the working directory) |
| `Ctrl + a` (`^a`) | Open *Actions, more actions* (access *Hide selected image* and *Shuffle pool images*) |

**Inside the *Find images* submenu:**

| Key | Action |
| :--- | :--- |
| `^f` | Trigger *Filter* (*Apply filter*) |
| `^ + Alt + f` | Toggle *Filter on tiers* and apply filter |
| `^ + Alt + a` | Toggle *Filter only archive* (Layer `X`) and apply filter |
| `^g` | Trigger *Get Selected* (select the highlighted search result) |

### Keyboard Keys (Inside Menu — Debug Flag Activated)

| Key | Action |
| :--- | :--- |
| `^ numpad_divide` | Toggle the debug logging level |

### Keyboard Keys (Main Menu Only)

| Key | Action |
| :--- | :--- |
| `Ctrl + n` (`^n`) | *New tier list* (discard working tier list and create a new one) |
| `Ctrl + d` (`^d`) | *Do continue tier list* (continue working on the current tier list) |
| `Ctrl + a` (`^a`) | *About* (view credits) |
| `Ctrl + l` (`^l`) | *Load* (load a previously saved tier list from its directory) |
| `Ctrl + s` (`^s`) | *Save full to new dir* (save working tier list to a new directory) |
| `ESC` | *Quit* (exit the program) |

---

## CLI Usage & Arguments

```text
usage: tierlist [-h] [-f] [-l] [-m] [-n] [-uu] [-d] [-t]

optional arguments:
  -h, --help            Show this help message and exit
  -f, --fullscreen      Activate full-screen display when starting the app
  -l, --multiplelogfiles
                        Create one log file per app execution instead of a single log file
  -m, --stdoutlog       Print logs to the console along with writing them to the log file
  -n, --nologdatetime   Omit timestamps from log entries
  -uu, --nodisplayscaled
                        Deactivate app screen scaling. Resolution depends on desktop size and
                        display scaling. Note that Pygame scaled is considered an experimental API
                        and is subject to change. On most systems, it is better to keep scaling
                        activated when using full-screen display mode.
  -d, --debug           Enable debug actions, information, and traces. This does not set the log
                        level to debug; use the shortcut (^ L_Alt + numpad_divide) to toggle log levels.
  -t, --debugtraces     Show debug backtrace information when an error occurs
```

### Default Optional Arguments

```text
fullscreen          False
multiplelogfiles    False
stdoutlog           False
nologdatetime       False
nodisplayscaled     False
debug               False
debugtraces         False
```

---

## Directory Structure & Persistence

```text
.
├── assets/          # Graphics, ... 
├── logs/            # Application execution logs
├── save_data/       # Saved tier list projects and the active working directory
│   └── save_data/   # Active working directory (wiped and overwritten on Load/New)
├── screenshots/     # Documentation screenshots
├── tierlist/        # Main Python package
│   ├── config/      # App configuration and settings
│   ├── help_info/   # In-app help screen text and guides
│   ├── levels/      # Tier board scene definitions
│   ├── models/      # Core data models, items, selectors, and visual effects
│   ├── persistence/ # Save, load, and image import/export logic
│   ├── screens/     # Screen states (main menu, tier list board, help)
│   ├── tools/       # Logging and utility helpers
│   ├── ui/          # In-app overlays, main menu UI, and pygame-gui managers
│   └── version/     # Package version metadata
└── upload_images/   # Drop new images here to import them into your pool via Load Images
```

### How Save & Load Works

* **`upload_images/`:** Place any images you want to add to a tier list here, then trigger **Load images** (`^l`) inside the tier list menu to import them into your **Pool**.
* **`save_data/save_data/` (Active Working Directory):**
  * The application always operates out of `save_data/save_data/` during a session.
  * Triggering **Quick save** (`^q`) updates the tier state directly inside this directory.
  * When you **Load** (`^l`) an existing project or start a **New tier list** (`^n`), the contents of `save_data/save_data/` are deleted and replaced with the newly loaded or initialized project files.
  * **Quick Backup** Triggering **Quick save** also copies the tier state old data files inside the directory `save_data/save_data/backup/`. These backup files can be restored in the usual directory `save_data/save_data/` using the menu action `Main Menu -> Actions, more actions -> Restore Last Backup Data` if something goes wrong while saving the tier state data.
  * **Important:** Always use **Save full to new dir** (`^s`) to export permanent backups into their own named folders inside `save_data/` (e.g., `save_data/jp_01_movies/`).

### Saved Project Layout

Each project directory inside `save_data/` is completely self-contained:

```text
save_data/<project_name>/
├── can_continue_app.json   # Session state flag indicating whether a working list can be resumed
├── items_not_initial.json  # Item metadata, filenames, and assigned tiers ("S"–"E", "X", or "" for Pool)
├── user.json               # User and session configuration metadata
└── images/                 # Full-size copies of all imported tier list images
    └── thumbnails/         # Auto-generated thumbnails used on the tier board and pool
```

### Examples of usage

Run the app:
```bash
python -m tierlist
```

Run the app starting in full-screen mode:
```bash
python -m tierlist -f
```

---

## To make 'Simple Tier List' work (Install & Run)

To run **Simple Tier List**:

1. Clone this repository to your local system.
2. Navigate to the project folder in your terminal.
3. Install the required dependencies: <br />
   $ pip install -r requirements.txt
4. Launch the application: <br />
   $ python -m tierlist

.
