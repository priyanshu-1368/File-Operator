# Personal Journal Manager

A menu-driven command-line journal application written in Python. It uses object-oriented programming, standard file handling (`r`, `w`, `a`, `x`), and structured exception handling to create, read, search, and delete personal journal entries stored in a local `.txt` file (`journal.txt`).

## Features

- **Add Entries:** Validates non-empty input, automatically creates `journal.txt` if it does not exist, and appends each entry separated by a blank line.
- **View All Entries:** Reads and displays all saved entries in a formatted terminal view, with friendly prompts if the file is missing or empty.
- **Search Entries:** Performs case-insensitive keyword matching across saved entries and prints all matching records.
- **Delete All Entries:** Requires explicit `yes` confirmation before clearing and removing `journal.txt` from disk.
- **Safe Error & Exit Handling:** Validates `.txt` file extensions and handles missing files, permission errors, OS errors, invalid menu choices, and `Ctrl+C` (`KeyboardInterrupt`) cleanly.

## Requirements

- Python 3.x
- No external libraries required (uses only the built-in `os` module)

## How to Run

Save the script as `file_operator.py` and run it from your terminal:

```bash
python file_operator.py
```

On first entry, `journal.txt` is created automatically in the same directory.

## Menu Options

| Option | Action | Description |
| :--- | :--- | :--- |
| `1` | Add a New Entry | Prompts for journal text and appends it to `journal.txt`. |
| `2` | View All Entries | Displays every saved entry from `journal.txt`. |
| `3` | Search for an Entry | Searches entries using a case-insensitive keyword. |
| `4` | Delete All Entries | Asks for `yes/no` confirmation, then clears and removes `journal.txt`. |
| `5` | Exit | Closes the application cleanly. |

## Code Overview

### `JournalManager` Class

| Method | Purpose |
| :--- | :--- |
| `__init__(filename="journal.txt")` | Validates that `filename` ends with `.txt` (raises `ValueError` otherwise) and stores the file path. |
| `_create_file_if_missing()` | Creates the journal file using exclusive creation mode (`"x"`), safely ignoring `FileExistsError`. |
| `add_entry(entry_text)` | Rejects empty input, creates the file if needed, and appends the formatted entry (`\n\n` separated). |
| `view_entries()` | Reads and prints all entries, or notifies the user if the file is empty or missing. |
| `search_entries(keyword)` | Splits entries by `\n\n` and returns all entries matching the keyword (case-insensitive). |
| `delete_entries()` | Confirms deletion with the user, clears the file, and deletes it via `os.remove()`. |

### Helper Functions

- `display_banner()` — Prints the application title banner.
- `display_menu()` — Prints the main menu options (`1`–`5`).
- `main()` — Initializes `JournalManager("journal.txt")` and runs the main input loop until exit or `KeyboardInterrupt`.

### File Modes Used

| Mode | Usage in Project |
| :--- | :--- |
| `"x"` | Creating `journal.txt` safely when it does not yet exist (`_create_file_if_missing`). |
| `"a"` | Appending new journal entries without overwriting previous ones (`add_entry`). |
| `"r"` | Reading entries for viewing and keyword search (`view_entries`, `search_entries`). |
| `"w"` | Clearing file contents before removing `journal.txt` (`delete_entries`). |

### Exceptions Handled

- `ValueError` — Triggered if a non-`.txt` filename is passed to `JournalManager`.
- `FileExistsError` — Handled when `_create_file_if_missing()` encounters an existing file.
- `FileNotFoundError` — Handled when viewing, searching, or deleting before any entries exist.
- `PermissionError` & `OSError` — Handled during file read, write, and delete operations.
- `KeyboardInterrupt` — Exits the menu loop gracefully when the user presses `Ctrl+C`.

## Sample Usage

![Sample Usage](Screenshots/image%20(1).png)

```text
+========================================+
|     PERSONAL JOURNAL MANAGER           |
+========================================+

+----------------------------------------+
|              MAIN MENU                 |
+----------------------------------------+
|  1. Add a New Entry                    |
|  2. View All Entries                   |
|  3. Search for an Entry                |
|  4. Delete All Entries                 |
|  5. Exit                               |
+----------------------------------------+

>> Enter your choice (1-5): 1

>> Enter your journal entry:
Finished building the Personal Journal Manager in Python.

[+] Entry added successfully!
```
