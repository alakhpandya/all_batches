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
    "NI": ("Not Urgent & Important", "Fix a time for these", "green"),
    "UN": ("Urgent & Not Important", "Do quickly, delegate or say no", "orange"),
    "NN": ("Not Urgent & Not Important", "Only when everything else is done", "gray"),
}
IMPORTANT = ("UI", "NI")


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
            task[field] = st.session_state[widget_key]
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

def show_task(task):
    check_col, menu_col = st.columns([5, 1], vertical_alignment="center")

    label = escape(task["title"])
    if task["done"]:
        label = f"~~{label}~~"
    if task["due"]:
        due = date.fromisoformat(task["due"])
        text = f"Due {due:%d %b %Y}"
        if not task["done"] and due < date.today():
            text = f":red[**Overdue** ({due:%d %b %Y})]"
        elif not task["done"] and due == date.today():
            text = ":orange[**Due today**]"
        label += f" · {text}"

    done_key = f"done_{task['id']}"
    check_col.checkbox(label, value=task["done"], key=done_key,
                       on_change=update_task, args=(task["id"], "done", done_key))

    with menu_col.popover("⋯"):
        type_key = f"type_{task['id']}"
        st.selectbox("Move to", list(TYPES), index=list(TYPES).index(task["type"]),
                     format_func=lambda t: TYPES[t][0], key=type_key,
                     on_change=update_task, args=(task["id"], "type", type_key))
        st.button("Delete", key=f"delete_{task['id']}",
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

# The frog: the most pressing important task
frog = next((t for kind in IMPORTANT for t in open_tasks if t["type"] == kind), None)
if frog:
    st.success(f"**Your frog right now:** {escape(frog['title'])}", icon="🐸")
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
