# AUREX AI

A general-purpose personal assistant MVP built with Python and Streamlit. It includes an AI chat interface, searchable notes, and a simple task list.

## Features
- Chat interface using an OpenAI-compatible Chat Completions API
- Save, search and delete notes
- Add, complete and delete tasks
- Simple settings and privacy guidance

## Run locally
1. Install Python 3.10 or newer.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the app: `streamlit run app.py`

## Configure AI
In Streamlit Community Cloud, open the app's Settings → Secrets and add:

```toml
OPENAI_API_KEY = "your-api-key"
OPENAI_MODEL = "gpt-4o-mini"
OPENAI_BASE_URL = "https://api.openai.com/v1"
```

An API key and API billing/credits are separate from a ChatGPT subscription. You can run the app without an API key, but AI chat will not answer until a valid key is configured.

## Data storage and limitations
Notes and tasks use a local SQLite database. Streamlit Community Cloud's local filesystem is not guaranteed to persist across restarts or redeployments, so this MVP is not suitable as the only copy of important data. Do not store passwords or highly sensitive information.

This is an early MVP. It does not yet browse the web, send messages, execute external actions, or run autonomous background agents. Consequential actions and integrations will need explicit permission and further development.
