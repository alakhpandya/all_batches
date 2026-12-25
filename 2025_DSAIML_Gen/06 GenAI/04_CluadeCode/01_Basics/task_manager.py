"""A simple Urgent/Important task manager.  Run with: streamlit run task_manager.py"""

import json
import re
import uuid
from datetime import date
from pathlib import Path

import streamlit as st

DATA_FILE = Path(__file__).with_name("tasks.json")

# type id -> (heading, advice, colour)
TYPES = {
    "UI": ("Urgent & Important", "Do these first", "red"),
    "NI": ("Not Urgent But Important", "Fix a time for these", "green"),
    "UN": ("Urgent But Not Important", "Do quickly, delegate or say no", "orange"),
    "NN": ("Neither Urgent Nor Important", "Only when everything else is done", "gray"),
}
IMPORTANT = ("UI", "NI")
FROGS_PER_TYPE = 3   # how many tasks of each important type are shown as frogs
SOON_DAYS = 2        # tasks due within this many days are highlighted


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        # Keep the unreadable file aside so that saving does not destroy it
        DATA_FILE.replace(DATA_FILE.with_suffix(".backup.json"))
        return []


def save_tasks(tasks):
    # Write to a temporary file first, so a crash cannot leave a half-written file
    temp = DATA_FILE.with_suffix(".tmp")
    temp.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
    temp.replace(DATA_FILE)


def by_priority(task):
    """Open tasks first, then earliest due date; tasks without a date go last."""
    return task["done"], task["due"] or "9999-99-99"


def escape(text):
    """Show the task title as typed instead of treating it as Markdown."""
    return re.sub(r"([\\`*_{}\[\]<>()#+\-.!|~:$])", r"\\\1", text)


# ---------- Actions (run before the page is redrawn) ----------

def update_task(task_id, field, widget_key):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            value = st.session_state[widget_key]
            if field == "due":  # the date picker gives a date (or None when cleared)
                value = value.isoformat() if value else None
            task[field] = value
            if field == "done" and task["done"] and task["type"] not in IMPORTANT:
                waiting = sum(not t["done"] and t["type"] in IMPORTANT for t in tasks)
                if waiting:
                    st.session_state.nudge = (
                        f"You finished a not-important task, but {waiting} "
                        "important task(s) are still waiting."
                    )
    save_tasks(tasks)


def delete_task(task_id):
    save_tasks([t for t in load_tasks() if t["id"] != task_id])


def clear_completed():
    save_tasks([t for t in load_tasks() if not t["done"]])


# ---------- Page ----------

def due_text(task):
    """Return (text, is_soon) describing the due date of a task ("" if it has none)."""
    if not task["due"]:
        return "", False
    due = date.fromisoformat(task["due"])
    text = f"Due {due:%d %b %Y}"
    if task["done"]:
        return text, False
    days_left = (due - date.today()).days
    if days_left < 0:
        return f":red[**Overdue** ({due:%d %b %Y})]", False
    if days_left <= SOON_DAYS:
        when = "today" if days_left == 0 else "tomorrow" if days_left == 1 else f"in {days_left} days"
        return f"**Due {when}** ({due:%d %b})", True
    return text, False


def highlight(text, is_soon):
    """Coloured background that stays readable in both the light and the dark theme."""
    return f":orange-background[{text}]" if is_soon else text


def show_task(task):
    check_col, menu_col = st.columns([3, 1], vertical_alignment="center")

    label = escape(task["title"])
    if task["done"]:
        label = f"~~{label}~~"
    text, soon = due_text(task)
    if text:
        label += f" · {text}"
    label = highlight(label, soon)

    done_key = f"done_{task['id']}"
    check_col.checkbox(label, value=task["done"], key=done_key,
                       on_change=update_task, args=(task["id"], "done", done_key))

    with menu_col.popover("Edit", icon=":material/edit:"):
        type_key = f"type_{task['id']}"
        st.selectbox("Move to", list(TYPES), index=list(TYPES).index(task["type"]),
                     format_func=lambda t: TYPES[t][0], key=type_key,
                     on_change=update_task, args=(task["id"], "type", type_key))
        due_key = f"due_{task['id']}"
        st.date_input("Due date" if task["due"] else "Add a due date (optional)",
                      value=date.fromisoformat(task["due"]) if task["due"] else None,
                      key=due_key,
                      on_change=update_task, args=(task["id"], "due", due_key))
        st.button("Delete task", key=f"delete_{task['id']}", icon=":material/delete:",
                  on_click=delete_task, args=(task["id"],))


st.set_page_config(page_title="Eat the Frog", page_icon="🐸", layout="wide")
st.title("🐸 Eat the Frog")

with st.form("add_task", clear_on_submit=True):
    title = st.text_input("What do you need to do?", max_chars=200)
    type_col, due_col = st.columns(2)
    task_type = type_col.selectbox("Type", list(TYPES), format_func=lambda t: TYPES[t][0])
    due = due_col.date_input("Due date (optional)", value=None)
    if st.form_submit_button("Add task", type="primary"):
        if title.strip():
            save_tasks(load_tasks() + [{
                "id": uuid.uuid4().hex,
                "title": title.strip(),
                "type": task_type,
                "due": due.isoformat() if due else None,
                "done": False,
            }])
        else:
            st.error("Please type a task first.")

tasks = sorted(load_tasks(), key=by_priority)
open_tasks = [t for t in tasks if not t["done"]]

# The frogs: the most pressing tasks of each important type (open_tasks is already
# ordered by due date, tasks without a date last)
frogs = [t for kind in IMPORTANT
         for t in [t for t in open_tasks if t["type"] == kind][:FROGS_PER_TYPE]]
if frogs:
    lines = []
    for t in frogs:
        text, soon = due_text(t)
        line = f"{escape(t['title'])} · {text}" if text else escape(t["title"])
        lines.append(f"- {highlight(line, soon)} *({TYPES[t['type']][0]})*")
    st.success("**Your frogs right now:**\n" + "\n".join(lines), icon="🐸")
else:
    st.info("No important task pending.")

if "nudge" in st.session_state:
    st.warning(st.session_state.pop("nudge"), icon="⚠️")

# 2 x 2 grid of task types
columns = st.columns(2) + st.columns(2)
for column, (type_id, (heading, advice, colour)) in zip(columns, TYPES.items()):
    with column.container(border=True):
        st.subheader(f":{colour}[{heading}]")
        st.caption(advice)
        in_type = [t for t in tasks if t["type"] == type_id]
        for task in in_type:
            show_task(task)
        if not in_type:
            st.write("No tasks here.")

done_count = len(tasks) - len(open_tasks)
st.caption(f"{len(open_tasks)} open, {done_count} completed")
st.button("Clear completed", on_click=clear_completed, disabled=not done_count)
