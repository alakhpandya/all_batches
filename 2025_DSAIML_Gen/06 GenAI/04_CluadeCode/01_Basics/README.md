# 🐸 Eat the Frog – Task Manager

A small task manager built with [Streamlit](https://streamlit.io/). It sorts your tasks into the four quadrants of the Eisenhower matrix (urgent vs. important) and keeps the most pressing important tasks – your "frogs" – at the top of the page.

The whole app is one file, [task_manager.py](task_manager.py). Tasks are saved in `tasks.json` next to it, so there is no database to set up.

## Features

- **Four quadrants** – every task has a type:

  | Type | Advice shown in the app |
  |---|---|
  | Urgent & Important | Do these first |
  | Not Urgent But Important | Fix a time for these |
  | Urgent But Not Important | Do quickly, delegate or say no |
  | Neither Urgent Nor Important | Only when everything else is done |

- **Your frogs right now** – a banner listing up to 3 open tasks from *Urgent & Important* and up to 3 from *Not Urgent But Important* (the ones with the earliest due dates). Tasks without a due date come last.
- **Optional due dates** – set one when you add a task, or add, change or clear it later from the task's **Edit** menu.
- **Deadline highlighting** – open tasks due today, tomorrow or within 2 days get an orange background, and overdue tasks are shown in red. Streamlit adapts these colours to the light and dark themes. The 2-day window is the `SOON_DAYS` constant in `task_manager.py`.
- **Edit menu on every task** – move a task to another quadrant, set its due date, or delete it.
- **Tick to complete** – completed tasks are struck through and can be removed together with **Clear completed**.
- **Gentle nudge** – if you finish a not-important task while important ones are still waiting, the app reminds you.

## Requirements

- Python 3.9 or newer (developed with Python 3.11)
- Streamlit **1.64.0**, pinned in [requirements.txt](requirements.txt). The app uses `st.popover` and Material icons, and Streamlit changes quickly, so install it in a virtual environment instead of system-wide.

## Getting started

The project uses a virtual environment (`.venv`) so that its libraries stay at the versions in `requirements.txt`, whatever else is installed on your computer.

**1. Create the virtual environment (once):**

```bash
python -m venv .venv
```

**2. Activate it (every time you open a new terminal):**

| Shell | Command |
|---|---|
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Git Bash, macOS, Linux | `source .venv/Scripts/activate` on Windows, `source .venv/bin/activate` on macOS and Linux |

If PowerShell refuses to run the script, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and try again.

**3. Install the pinned libraries (once, and again whenever `requirements.txt` changes):**

```bash
pip install -r requirements.txt
```

**4. Run the app:**

```bash
streamlit run task_manager.py
```

Streamlit opens the app in your browser, usually at <http://localhost:8501>.

Without activating anything, you can also run the app straight from the virtual environment:

```bash
.venv/Scripts/python -m streamlit run task_manager.py     # Windows
.venv/bin/python -m streamlit run task_manager.py         # macOS / Linux
```

### Upgrading a library on purpose

Change the version in `requirements.txt`, run `pip install -r requirements.txt` again, and check that the app still works. The `.venv` folder is listed in `.gitignore`, so it is not committed. Anyone who clones the project creates their own with the steps above.

## How to use

1. Type what you need to do, pick a type, optionally pick a due date, and press **Add task**.
2. Tick the checkbox next to a task when it is done.
3. Press **Edit** beside a task to move it, change its due date, or delete it.
4. Check the green **Your frogs right now** box to see what to work on first.

## Data

Tasks are stored in `tasks.json` in the same folder as the script. Each task looks like this:

```json
{
  "id": "3f2a9c...",
  "title": "Write project report",
  "type": "UI",
  "due": "2026-12-20",
  "done": false
}
```

- `type` is one of `UI` (Urgent & Important), `NI` (Not Urgent But Important), `UN` (Urgent But Not Important) or `NN` (Neither Urgent Nor Important).
- `due` is an ISO date (`YYYY-MM-DD`) or `null`.
- The file is written to a temporary file first and then swapped in, so a crash cannot leave it half-written.
- If `tasks.json` cannot be read, it is renamed to `tasks.backup.json` and the app starts with an empty list instead of overwriting it.

## Customising

Both settings are constants near the top of [task_manager.py](task_manager.py):

| Constant | Default | Meaning |
|---|---|---|
| `FROGS_PER_TYPE` | `3` | How many tasks of each important type appear as frogs |
| `SOON_DAYS` | `2` | Open tasks due within this many days are highlighted |

## Project files

| File | Purpose |
|---|---|
| `task_manager.py` | The Streamlit app |
| `requirements.txt` | Pinned library versions for the virtual environment |
| `.gitignore` | Keeps `.venv/`, `__pycache__/` and temporary data files out of git |
| `.venv/` | The virtual environment (local only, not committed) |
| `tasks.json` | Your saved tasks (created and updated by the app) |
| `project_ideas.md` | Notes on project ideas |
