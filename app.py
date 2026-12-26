import os
import sqlite3
from datetime import date
import requests
import streamlit as st

st.set_page_config(page_title="AUREX AI", page_icon="✦", layout="centered")

DB_PATH = "aurex_data.db"

def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute("""CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT NOT NULL,
        title TEXT NOT NULL,
        body TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        due_date TEXT,
        priority TEXT DEFAULT 'Normal',
        done INTEGER DEFAULT 0
    )""")
    conn.commit()
    return conn

db = get_db()

def get_secret(name, default=""):
    try:
        return st.secrets.get(name, default)
    except Exception:
        return os.getenv(name, default)

def ask_ai(messages):
    api_key = get_secret("OPENAI_API_KEY")
    base_url = get_secret("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = get_secret("OPENAI_MODEL", "gpt-4o-mini")
    if not api_key:
        return None, "AI chat needs an API key. Add OPENAI_API_KEY in Streamlit app Settings → Secrets. A ChatGPT subscription is not an API key."
    try:
        response = requests.post(
            base_url + "/chat/completions",
            headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json"},
            json={"model": model, "messages": messages, "temperature": 0.5},
            timeout=60,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"], None
    except requests.RequestException as exc:
        detail = ""
        try:
            detail = exc.response.text[:500] if exc.response is not None else str(exc)
        except Exception:
            detail = str(exc)
        return None, "AI request failed: " + detail
    except (KeyError, IndexError, ValueError):
        return None, "The AI provider returned an unexpected response."

st.title("✦ AUREX AI")
st.caption("Your personal assistant for learning, building, research and everyday work.")

page = st.radio("Go to", ["Chat", "Notes", "Tasks", "Settings"], horizontal=True)

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {"role": "system", "content": "You are AUREX AI, a helpful general-purpose assistant. Be clear, honest and practical. Explain steps simply. Never claim to have performed an action unless it was actually performed. Ask permission before consequential external actions. If uncertain, say so."}
    ]

if page == "Chat":
    st.subheader("Chat with AUREX")
    for msg in st.session_state.chat_messages:
        if msg["role"] == "system":
            continue
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    prompt = st.chat_input("Ask anything...")
    if prompt:
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer, error = ask_ai(st.session_state.chat_messages)
                if answer:
                    st.markdown(answer)
                    st.session_state.chat_messages.append({"role": "assistant", "content": answer})
                else:
                    st.warning(error)
    if st.button("Clear chat"):
        st.session_state.chat_messages = [st.session_state.chat_messages[0]]
        st.rerun()

elif page == "Notes":
    st.subheader("Your notes")
    with st.form("save_note", clear_on_submit=True):
        subject = st.text_input("Subject or category")
        title = st.text_input("Note title")
        body = st.text_area("Write your note", height=160)
        submitted = st.form_submit_button("Save note")
    if submitted:
        if subject.strip() and title.strip() and body.strip():
            db.execute("INSERT INTO notes(subject,title,body) VALUES(?,?,?)",
                       (subject.strip(), title.strip(), body.strip()))
            db.commit()
            st.success("Note saved.")
        else:
            st.warning("Fill in the subject, title and note.")
    search = st.text_input("Search notes")
    rows = db.execute(
        "SELECT id,subject,title,body,created_at FROM notes WHERE subject LIKE ? OR title LIKE ? OR body LIKE ? ORDER BY id DESC",
        tuple(["%" + search + "%"] * 3)
    ).fetchall()
    for note_id, subject, title, body, created in rows:
        with st.expander(f"{title} · {subject}"):
            st.caption(created)
            st.write(body)
            if st.button("Delete note", key=f"delnote{note_id}"):
                db.execute("DELETE FROM notes WHERE id=?", (note_id,))
                db.commit()
                st.rerun()

elif page == "Tasks":
    st.subheader("Tasks and reminders")
    with st.form("add_task", clear_on_submit=True):
        task_text = st.text_input("What needs to be done?")
        due = st.date_input("Due date", value=date.today())
        priority = st.selectbox("Priority", ["Low", "Normal", "High"])
        submitted = st.form_submit_button("Add task")
    if submitted:
        if task_text.strip():
            db.execute("INSERT INTO tasks(task,due_date,priority) VALUES(?,?,?)",
                       (task_text.strip(), due.isoformat(), priority))
            db.commit()
            st.success("Task added.")
        else:
            st.warning("Enter a task first.")
    st.markdown("**Your task list**")
    tasks = db.execute("SELECT id,task,due_date,priority,done FROM tasks ORDER BY done, due_date").fetchall()
    for task_id, task_text, due, priority, done in tasks:
        col1, col2 = st.columns([5, 1])
        with col1:
            checked = st.checkbox(f"{task_text} · {due or 'No date'} · {priority}",
                                  value=bool(done), key=f"task{task_id}")
        with col2:
            if st.button("Delete", key=f"deltask{task_id}"):
                db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
                db.commit()
                st.rerun()
        if int(checked) != int(done):
            db.execute("UPDATE tasks SET done=? WHERE id=?", (int(checked), task_id))
            db.commit()
            st.rerun()

elif page == "Settings":
    st.subheader("AI connection")
    st.write("AUREX uses an OpenAI-compatible API endpoint. Add these values in your Streamlit app's Secrets settings:")
    st.code('OPENAI_API_KEY = "your-api-key"\nOPENAI_MODEL = "gpt-4o-mini"\nOPENAI_BASE_URL = "https://api.openai.com/v1"')
    st.info("Your ChatGPT plan does not automatically include API credits. API usage may be billed separately.")
    st.subheader("Data and privacy")
    st.write("Notes and tasks are stored in a local SQLite database beside this app. Streamlit Community Cloud storage may reset when the app restarts or redeploys. Do not enter passwords, financial secrets or other highly sensitive information.")
    st.write("AUREX does not currently perform external actions, send messages, browse websites or run background agents. It is a chat-and-organize MVP.")

st.divider()
st.caption("AUREX AI · Early version");
