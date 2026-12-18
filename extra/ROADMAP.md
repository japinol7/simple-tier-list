# Roadmap — Simple Tier List

This document outlines the planned development phases for **Simple Tier List**, moving from its initial private streaming tool roots (`v0.0.1`) toward its first public release (`v0.1.0`) and beyond.

---

## Completed Foundation (`v0.0.1`)

* **SABCDE + X + Pool Architecture:** Six ranked tiers (`S`–`E`), a bottom staging `Pool`, and a hidden archive layer (`X`).
* **Tier Isolation & Row Scrolling:** Right-click any tier header to isolate it and scroll through large collections (84+ items) using `Page Up`, `Page Down`, `Home`, and `End`.
* **In-App Search & Filtering:** Filter items by filename across the Pool, active tiers, or hidden layer `X`.
* **Image Zoom & Docking:** Right-click to inspect items with left, right, or cursor-floating preview modes.
* **Self-Contained Project Saves & Fallbacks:** Automatic thumbnail caching, fallback placeholder handling (`frame_image_not_available.jpg`), auto quick-save on returning to the Main Menu, and full directory backups.

---

## Phase 1: `v0.1.0` — First Public Release (Polish & Safety)

*Goal: Ensure the core workflow is safe, resilient*

* [x] **Pool Isolation Mode:** Add an action/shortcut to hide all tiers (`S`–`E`) and expand the `Pool` across the canvas, reusing row scrolling (`Page Up`, `Page Down`, `Home`, `End`) for large unranked queues.
* [x] **Reset Thumbnails (Main Menu):** Add a Main Menu maintenance option to clear `save_data/save_data/images/thumbnails/` for the active working tier list so corrupted cached thumbnails regenerate cleanly on level load.
* [x] **Periodic Auto Quick-Save:** Automatically write `items_not_initial.json` in the background every few minutes during active sessions to protect against unexpected crashes or power loss.
* [x] **Delete Selected Image (with Confirmation):** Add an in-app action with a confirmation prompt to permanently delete a selected item, its image, and its cached thumbnail from the working project.
* [x] **Quick Backup:** Add quick backup of main data files inside the directory `save_data/save_data/backup/` before performing a quick save.
* [x] **Restore Last Backup Data:** Add a menu action to restore last backup data for troubleshooting when something goes wrong while saving the tier state data. Proposed menu action: `Main Menu -> Actions, more actions -> Restore Last Backup Data`.
* [x] **Add keyboard shortcuts to toggle tier isolation:** Add keyboard shortcuts to toggle tier isolation: s, a, b, c, d, e, z (pool).
* [x] **Move All Images from a Tier to the Pool:** Add a menu option to move all frame images from a tier to the pool. Also, add a menu option to move all frame images from all tiers to the pool.
* [x] **Move All Images from the Archive to the Pool:** Add a menu option to move all frame images from the archive to the pool. This action will unhide all the hidden images.
* [x] **Improve Image Filtering with Start/End Text Matching:**
  * Allow prefixing a search term with `^^` to match filenames that start with the specified text.
  * Allow appending `$$` to a search term to match filenames that end with the specified text.
* [x] **Improve Image Scrolling in Isolated Tier/Poll mode:**
  * When an isolated tier or the Pool contains more images than fit on screen, navigate its rows with the mouse wheel or keyboard. The mouse wheel and `Up` / `Down` move one row at a time; `Page Up` / `Page Down` move six rows at a time; `Home` and `End` jump to the beginning and end.

---

## Phase 2: `v0.2.0` — Sharing & Customization

*Goal: Deliver the top quality-of-life features for sharing tier lists and customizing categories.*

* [ ] **Export Tier List to Image (`.png` / `.jpg`):** Render tiers `S`–`E` and their ranked items into a single shareable image, with an option to include or exclude the `Pool` (or export the `Pool` separately).
* [ ] **Custom Tier Labels:** Allow users to rename display labels for tiers `S`–`E` per project while keeping internal save keys (`S`–`E`) unchanged.

---

## Phase 3: `v0.3.0+` — Power-User Utilities & Backlog

*Goal: Additional workflow enhancements informed by community feedback.*

* [ ] **Layer `X` Quick Toggle:** Add a shortcut to quickly swap the `Pool` view with the hidden archive layer `X` on the main board for easy review. Consider to swap it with the `E tier` instead.
* [ ] **Clipboard & External Viewer Actions:** Copy the selected item's filename (or full file path) to the clipboard, or open the original image in the default system viewer/browser.
* [ ] **Lightweight Tabular Export:** Export tier rankings (`Tier`, `Filename`) to `.csv` (and optionally `.xlsx`) for external analysis.
* [ ] **Multi-Step Undo / Redo:** Expand beyond single-item position restore (`r`) with a multistep action history (`u` / `U`, `Ctrl + Z` / `Ctrl + Y`).
