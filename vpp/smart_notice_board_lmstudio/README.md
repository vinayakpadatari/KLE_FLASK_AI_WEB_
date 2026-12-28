# Smart Notice Board — LM Studio + Streamlit

A local notice-board application that:
- Accepts notice text or TXT, PDF, and DOCX uploads.
- Generates a clear summary with important dates and actions.
- Translates the notice (Kannada, Hindi, English, Tamil, Telugu, and more).
- Saves processed notices locally in `notices.json`.
- Supports searching and deleting saved notices.

## Requirements
- Python 3.10+
- LM Studio installed
- A chat/instruct model downloaded and loaded in LM Studio

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted folder.
3. In LM Studio, load your model (your LFM model) and open **Local Server**.
4. Start the server. The usual API address is `http://localhost:1234/v1`.
5. Double-click `run_windows.bat`, or run these commands in a terminal:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

6. The app opens in your browser, usually at `http://localhost:8501`.

## Model ID / LFM model note
The app uses LM Studio's OpenAI-compatible chat completions API. It tries to detect loaded model IDs automatically. If detection fails, enter the exact model identifier shown in LM Studio in the sidebar. `local-model` is only a fallback label; use the actual ID if your server requires it.

## Troubleshooting
- **Could not list models:** Check that the LM Studio Local Server is started and that the URL ends in `/v1`.
- **Model not found:** Select or enter the exact model ID shown by LM Studio.
- **Connection refused:** Confirm LM Studio is running and listening on port 1234.
- **Poor translation:** Try a multilingual instruct model and review the result before publishing.

## Data and privacy
Saved notices are stored in `notices.json` in this project folder. Notice text is sent to the local LM Studio server configured in the sidebar. Do not expose the LM Studio server publicly.
