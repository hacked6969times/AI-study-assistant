# AUREX AI

A general-purpose personal assistant MVP built with Python and Streamlit. It includes a Gemini-powered chat interface, searchable notes, and a simple task list.

## Features
- Chat interface using the Google Gemini Developer API
- Save, search and delete notes
- Add, complete and delete tasks
- Simple settings and privacy guidance

## Run locally
1. Install Python 3.10 or newer.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the app: `streamlit run app.py`

## Configure Gemini
In Streamlit Community Cloud, open the app's Settings → Secrets and add:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
GEMINI_MODEL = "gemini-3.8-flash"
```

Create/manage a key in [Google AI Studio](https://aistudio.google.com/apikey). Never commit your key to GitHub or share it in chat. API access is subject to Google's model availability, quotas and pricing.

## Data storage and limitations
Notes and tasks use a local SQLite database. Streamlit Community Cloud's local filesystem is not guaranteed to persist across restarts or redeployments, so this MVP is not suitable as the only copy of important data. Do not store passwords or highly sensitive information.

This is an early MVP. It does not yet browse the web, send messages, execute external actions, or run autonomous background agents. Consequential actions and integrations will need explicit permission and further development.
