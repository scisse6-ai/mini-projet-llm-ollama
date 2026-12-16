"""Interface Streamlit de l'assistant conversationnel."""
import time

import streamlit as st

import config
import llm
from utils.history import ConversationHistory

st.set_page_config(page_title=config.APP_TITLE, page_icon="🤖", layout="centered")
st.title(f"🤖 {config.APP_TITLE}")

# --- État de session ---
if "history" not in st.session_state:
    st.session_state.history = ConversationHistory(config.DEFAULT_SYSTEM_PROMPT)
history: ConversationHistory = st.session_state.history

# --- Barre latérale ---
with st.sidebar:
    st.header("⚙️ Paramètres")

    try:
        models = llm.list_models()
    except llm.OllamaError as e:
        models = []
        st.error(str(e))

    if models:
        index = models.index(config.DEFAULT_MODEL) if config.DEFAULT_MODEL in models else 0
        model = st.selectbox("Modèle LLM", models, index=index)
        try:
            d = llm.model_info(model)
            st.caption(
                f"Famille : {d.get('family', '?')} · Taille : {d.get('parameter_size', '?')} "
                f"· Quantification : {d.get('quantization_level', '?')}"
            )
        except llm.OllamaError:
            pass
    else:
        model = config.DEFAULT_MODEL
        st.warning(f"Aucun modèle détecté. Essayez `ollama pull {config.DEFAULT_MODEL}`.")

    temperature = st.slider("Température", 0.0, 1.5, config.DEFAULT_TEMPERATURE, 0.1)

    system_prompt = st.text_area("Prompt système", history.system_prompt, height=150)
    history.set_system_prompt(system_prompt)

    if st.button("🗑️ Nouvelle conversation", use_container_width=True):
        history.reset()
        st.rerun()

    st.download_button("💾 Exporter en TXT", history.export_txt(),
                       file_name="conversation.txt", use_container_width=True)

    st.subheader("📊 Statistiques")
    st.json(history.stats())

# --- Affichage de l'historique ---
for m in history.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# --- Saisie utilisateur ---
if question := st.chat_input("Posez votre question..."):
    history.add("user", question)
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            start = time.time()
            answer = st.write_stream(
                llm.chat_stream(history.to_api_messages(), model, temperature)
            )
            history.add("assistant", answer)
            st.caption(f"⏱️ {time.time() - start:.1f} s · modèle : {model}")
        except llm.OllamaError as e:
            history.messages.pop()  # on retire la question restée sans réponse
            st.error(f"❌ {e}")
