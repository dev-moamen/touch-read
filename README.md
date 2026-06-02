# touch-read

A console‑based typing trainer that fetches book passages from public APIs (Gutendex & RapidAPI) and lets the user practice typing while measuring speed (WPM). The UI is built with **curses** and displays statistics, instructions, and a scrolling pad of the selected text.

Video Demo: https://youtu.be/MH5tMUBd4g0

---

## File Overview

| File / Module | Purpose | Key Functions / Classes |
|---------------|---------|--------------------------|
| `README.md` | Short project description and demo link. | — |
| `__init__.py` | Marks the directory as a package (empty). | — |
| `api_key.txt` | Stores the RapidAPI key (created/updated on first run). | — |
| `project.py` | Orchestrates the flow: fetch data, start curses UI, handle SIGINT, and display a final quote. | `int_kill`, `afterword`, `fetch_data`, `prompt` |
| `prompt_logic.py` | Implements the interactive curses screen where the user types the passage. | `SegmantScreen` (methods: `__init__`, `draw_static`, `draw_dynamic`, `wpm_metric`, `instructions`, `scroll_logic`, `scroll_up`, `refresh_all`, `set_break`) |
| `query_api.py` | Queries the Gutendex book catalogue, returns a formatted `PrettyTable` of results. | `get_query` |
| `segmant_api.py` | Retrieves a text segment either via RapidAPI (preferred) or Gutendex, and sanitises whitespace. Handles API‑key persistence. | `get_api`, `get_segmant` |
| `requirements.txt` | Pin‑points third‑party dependencies (`requests`, `prettytable`). | — |
| `test_project.py` | Unit tests for the public functions using `unittest.mock`. | `test_get_query`, `test_get_api`, `test_get_segmant` |
| `.gitignore` | Standard ignores for Python projects. | — |

---

## Core Functionality

### `project.py`
* **`int_kill`** – SIGINT handler that prints a goodbye line and exits cleanly.
* **`afterword`** – Prints a random inspirational quote after the typing session finishes.
* **`fetch_data`** – Calls `get_query` (optional) then fetches a text segment via `get_segmant`, storing it in the global `segmant`.
* **`prompt`** – Instantiates `SegmantScreen`, injects the fetched segment, and runs the curses UI.

### `prompt_logic.py` – `SegmantScreen`
* **`__init__`** – Sets up terminal dimensions, colour pairs, creates pad/windows, registers SIGINT to set `break_flag`, and enables non‑blocking input.
* **`draw_static`** – Clears the pad, writes the target passage, and shows static instructions.
* **`draw_dynamic`** – Main typing loop: reads keys (non‑blocking), updates the pad with correct/incorrect colour, tracks typed characters, calculates elapsed time, and updates WPM. Handles backspace, scrolling, and exit on `break_flag`.
* **`wpm_metric`** – Computes words‑per‑minute from typed characters and elapsed time.
* **`instructions`** – Shows contextual messages (start, fast reading, exit, Ctrl‑C hint).
* **`scroll_logic` / `scroll_up`** – Keeps the visible portion of the pad in sync with the cursor.
* **`refresh_all`** – Calls scrolling, WPM update, and refreshes all windows/pad in the required order.
* **`set_break`** – SIGINT handler that sets `break_flag` and forces the UI to show the exit instruction.

### `query_api.py`
* **`get_query`** – Prompts the user for a search term, calls the Gutendex API, builds a `PrettyTable` of title/author/language/id, and returns it (or `None` on “\0”).

### `segmant_api.py`
* **`get_api`** – Reads or writes the RapidAPI key in `api_key.txt`.
* **`get_segmant`** – Asks the user to choose an API, fetches a book by ID, extracts plain‑text lines, asks for a start line and segment length, then returns the cleaned passage (removes extra newlines/tabs/spaces).

### `test_project.py`
* Uses `unittest.mock.patch` to simulate user input and validates the public functions return the expected structures or values.

---

## How the Pieces Fit Together
1. **Startup (`project.py` main)** – Register SIGINT → `fetch_data()` → obtains a passage via `segmant_api.get_segmant()` (or skips with `None`).
2. **Curses UI** – `curses.wrapper(prompt)` creates the curses screen and passes the `stdscr` to `SegmantScreen`.
3. **User Interaction** – `draw_static` shows the passage; `draw_dynamic` runs the typing loop, updates WPM, handles backspace, scrolling, and exit via Ctrl‑C (`set_break`).
4. **Shutdown** – When the loop ends, `afterword()` prints a random quote, and the program exits gracefully.

---
