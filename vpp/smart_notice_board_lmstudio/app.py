import os
import json
from datetime import datetime
from pathlib import Path

import requests
import streamlit as st
from openai import OpenAI

APP_DIR = Path(__file__).parent
DATA_FILE = APP_DIR / "notices.json"

st.set_page_config(page_title="Smart Notice Board", page_icon="📢", layout="wide")

DEFAULT_BASE_URL = os.getenv("LM_STUDIO_BASE_URL", "http://localhost:1234/v1")
DEFAULT_API_KEY = os.getenv("LM_STUDIO_API_KEY", "lm-studio")

def load_notices():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []

def save_notices(items):
    DATA_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

def get_model_ids(base_url, api_key):
    try:
        response = requests.get(
            base_url.rstrip("/") + "/models",
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=5,
        )
        response.raise_for_status()
        data = response.json().get("data", [])
        return [item.get("id") for item in data if item.get("id")]
    except Exception:
        return []

def make_client(base_url, api_key):
    return OpenAI(base_url=base_url.rstrip("/"), api_key=api_key or "lm-studio")

def ask_model(client, model, system_prompt, user_prompt, temperature=0.3):
    result = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=temperature,
    )
    return result.choices[0].message.content.strip()

def extract_text(uploaded_file):
    name = uploaded_file.name.lower()
    raw = uploaded_file.getvalue()
    if name.endswith(".txt"):
        return raw.decode("utf-8", errors="ignore")
    if name.endswith(".pdf"):
        from pypdf import PdfReader
        import io
        reader = PdfReader(io.BytesIO(raw))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        from docx import Document
        import io
        doc = Document(io.BytesIO(raw))
        return "\n".join(p.text for p in doc.paragraphs)
    raise ValueError("Supported formats are TXT, PDF, and DOCX.")

st.title("📢 Smart Notice Board")
st.caption("Summarize notices and translate them into multiple languages using your local LM Studio model.")

with st.sidebar:
    st.header("LM Studio connection")
    base_url = st.text_input("API Base URL", value=DEFAULT_BASE_URL,
                             help="LM Studio local server normally uses http://localhost:1234/v1")
    api_key = st.text_input("API key", value=DEFAULT_API_KEY, type="password")
    found_models = get_model_ids(base_url, api_key)
    if found_models:
        model = st.selectbox("Loaded model", options=found_models)
        st.success("LM Studio server is reachable.")
    else:
        model = st.text_input("Model ID", value=os.getenv("LM_STUDIO_MODEL", "local-model"),
                              help="Enter the model ID shown in LM Studio. You can also use 'local-model' if accepted by your server.")
        st.warning("Could not list models. Check that LM Studio's Local Server is running.")
    st.markdown("---")
    st.markdown("**LM Studio setup**")
    st.markdown("1. Load your LFM model in LM Studio.\\n2. Start the Local Server.\\n3. Keep the server URL above, usually port 1234.")

tab1, tab2 = st.tabs(["Create / process notice", "Saved notice board"])

with tab1:
    left, right = st.columns([1, 1])
    with left:
        st.subheader("Notice input")
        title = st.text_input("Notice title", placeholder="e.g. Holiday announcement")
        category = st.selectbox("Category", ["General", "Academic", "Examination", "Events", "Fees", "Holiday", "Urgent"])
        source_text = st.text_area("Paste notice text", height=260, placeholder="Paste the full notice here...")
        uploaded = st.file_uploader("Or upload a notice", type=["txt", "pdf", "docx"])
        if uploaded:
            try:
                extracted = extract_text(uploaded)
                source_text = st.text_area("Extracted notice text (you can edit it)", value=extracted, height=220)
            except Exception as exc:
                st.error(f"Could not read this file: {exc}")

        language = st.selectbox("Translate into", [
            "Kannada", "English", "Hindi", "Tamil", "Telugu", "Malayalam",
            "Marathi", "Bengali", "Gujarati", "Urdu", "French", "Spanish"
        ], index=0)
        run = st.button("✨ Summarize and translate", type="primary", use_container_width=True)

    with right:
        st.subheader("AI results")
        if run:
            if not source_text.strip():
                st.error("Please paste or upload the notice first.")
            else:
                try:
                    client = make_client(base_url, api_key)
                    with st.spinner("Asking your local model to summarize and translate..."):
                        summary = ask_model(
                            client, model,
                            "You are a careful notice-board assistant. Summarize notices accurately. Do not invent dates, places, names, rules, or deadlines. Preserve important facts.",
                            "Summarize this notice in clear, simple bullet points. Include important dates, actions required, audience, and contact details only if present. If a detail is missing, say it is not specified.\n\nNOTICE:\n" + source_text
                        )
                        translation = ask_model(
                            client, model,
                            "You are a professional translator. Translate faithfully and naturally. Preserve names, dates, numbers, deadlines, and meaning. Do not add information.",
                            f"Translate the following notice into {language}. Return only the translated notice, keeping its structure readable.\n\nNOTICE:\n{source_text}"
                        )
                    st.markdown("#### Summary")
                    st.markdown(summary)
                    st.markdown(f"#### Translation ({language})")
                    st.markdown(translation)

                    if st.button("Save this notice", key="save_notice"):
                        items = load_notices()
                        items.insert(0, {
                            "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
                            "title": title.strip() or "Untitled notice",
                            "category": category,
                            "created": datetime.now().strftime("%d %b %Y, %I:%M %p"),
                            "original": source_text,
                            "summary": summary,
                            "language": language,
                            "translation": translation,
                        })
                        save_notices(items)
                        st.success("Notice saved to the board.")
                except Exception as exc:
                    st.error(f"LM Studio request failed: {exc}")
                    st.info("Check that the model is loaded, the Local Server is started, and the Model ID is correct.")

with tab2:
    st.subheader("Notice board")
    items = load_notices()
    if not items:
        st.info("No saved notices yet. Process a notice and save it to see it here.")
    else:
        search = st.text_input("Search saved notices")
        filtered = [n for n in items if search.lower() in (n.get("title", "") + n.get("category", "") + n.get("original", "")).lower()]
        st.caption(f"{len(filtered)} notice(s)")
        for notice in filtered:
            with st.expander(f"{notice.get('title')} · {notice.get('category')} · {notice.get('created')}"):
                st.markdown("**Summary**")
                st.markdown(notice.get("summary", ""))
                st.markdown(f"**Translation ({notice.get('language', '')})**")
                st.markdown(notice.get("translation", ""))
                with st.expander("Original notice"):
                    st.write(notice.get("original", ""))
                if st.button("Delete notice", key="delete_" + notice["id"]):
                    save_notices([n for n in items if n["id"] != notice["id"]])
                    st.rerun()

st.markdown("---")
st.caption("Your notice text is sent only to the LM Studio server configured above. Keep LM Studio running locally while using this app.")
