# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

"Eat the Frog" is a single-file Streamlit task manager built around the Eisenhower matrix. All code is in `task_manager.py`; tasks persist to `tasks.json` beside it. See `README.md` for the user-facing feature list.

This folder is a subdirectory of a much larger git repository (`all_batches`, which holds many unrelated course folders). Run git commands knowing that `git status` shows changes well outside this folder, and stage only files under this directory.

## Commands

Use the project's virtual environment (`.venv`, gitignored). There is no test suite, linter, or build step.

```bash
pip install -r requirements.txt                      # Streamlit is pinned to 1.64.0
streamlit run task_manager.py                        # serves at http://localhost:8501
.venv/Scripts/python -m streamlit run task_manager.py  # without activating (Windows; use .venv/bin/python on macOS/Linux)
```

Streamlit changes quickly and the app depends on recent APIs (`st.popover`, Material icons, `:orange-background[...]` markdown, `vertical_alignment`), so keep the pin and check the app by hand after any version bump.

## Architecture

Streamlit re-executes the whole script on every interaction, and the code is written around that:

- **`tasks.json` is the only source of truth; there is no in-memory task state.** Every action calls `load_tasks()`, mutates, then `save_tasks()`. The page body reloads from disk on each rerun. Don't cache tasks in `st.session_state`.
- **Mutations run as widget callbacks** (`on_change` / `on_click`: `update_task`, `delete_task`, `clear_completed`). Callbacks execute *before* the script reruns, so the redrawn page already reflects the saved change. `update_task(task_id, field, widget_key)` reads the new value from `st.session_state[widget_key]` and is shared by the done checkbox, the type selectbox, and the due-date picker. The date picker's value is converted to an ISO string (or `None` when cleared) there.
- **Widget keys embed the task id** (`done_<id>`, `type_<id>`, `due_<id>`, `delete_<id>`), so each task's widgets keep their state when the sort order changes. Keep this when adding per-task widgets.
- **The nudge** (warning when a not-important task is completed while important ones remain) is set inside the `update_task` callback via `st.session_state.nudge` and popped on the next render. It is the one place callbacks pass a message to the page.
- **Persistence safety**: `save_tasks` writes `tasks.tmp` and then `replace`s it over `tasks.json`. If `tasks.json` fails to parse, `load_tasks` moves it to `tasks.backup.json` and starts empty, so it never overwrites a corrupt file.
- **Page layout** (bottom of the file): add-task form, then the "frogs" banner (up to `FROGS_PER_TYPE` open tasks from each type in `IMPORTANT`, ordered by `by_priority`), then a 2x2 grid of containers built from `TYPES`, then the completed counter and "Clear completed".

## Data model and conventions

- Task: `{"id": uuid4 hex, "title": str, "type": "UI"|"NI"|"UN"|"NN", "due": "YYYY-MM-DD" | null, "done": bool}`. The `TYPES` dict maps each type id to `(heading, advice, colour)`; `IMPORTANT = ("UI", "NI")` decides what counts as a frog and when the nudge fires.
- Sorting (`by_priority`) puts open tasks first, then earliest due date, with undated tasks last via the `"9999-99-99"` sentinel. It relies on ISO date strings sorting lexicographically.
- Task titles are user text rendered through Streamlit Markdown, so always pass them through `escape()` before interpolating into labels. The deadline highlighting itself uses Markdown directives (`:orange-background[...]`, `:red[...]`) built in `due_text()` / `highlight()`.
- `tasks.json` is tracked in git, so running the app dirties it in `git status`. Don't commit the user's task data unless they ask.
