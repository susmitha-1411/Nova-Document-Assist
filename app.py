
import streamlit as st

from utils.pdf_reader import extract_text_from_pdf
from utils.gemini_helper import ask_gemini, transcribe_audio


LANGUAGES = {
    "English": "English",
    "తెలుగు": "Telugu",
    "తెలుగు + English": "Telugu mixed with English"
}


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Nova Document Assistant",
    page_icon="📘",
    layout="wide"
)


# CUSTOM CSS
st.markdown("""
<style>

.stApp {
    background: #eef3fa;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    max-width: 1500px;
}

/* HEADER */
.brand {
    font-size: 30px;
    font-weight: 700;
    color: #202b3a;
    padding: 8px 0 20px 0;
}

/* SECTION TITLES */
.small-title {
    font-size: 20px;
    font-weight: 600;
    color: #26364c;
}

/* WELCOME SECTION */
.welcome {
    text-align: center;
    padding-top: 100px;
    padding-bottom: 50px;
}

.welcome h2 {
    color: #26364c;
    font-size: 27px;
}

.welcome p {
    color: #8491a3;
    font-size: 15px;
}

/* BUTTONS */
div.stButton > button {
    border-radius: 12px;
    border: 1px solid #d5e1f0;
    background: #ffffff;
    color: #26364c;
    font-weight: 600;
    transition: 0.2s;
}

div.stButton > button:hover {
    border-color: #668fe0;
    color: #315fae;
    background: #f0f6ff;
}

/* INPUT BOX */
div[data-testid="stTextInput"] input {
    border-radius: 12px;
}

/* FILE UPLOADER */
div[data-testid="stFileUploader"] {
    background: #f8fbff;
    border-radius: 12px;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #e4ebf6;
}

/* CONTAINER CARD */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(135deg, #f8fbff, #edf5ff);
    border: 1px solid #d5e5fa;
    border-radius: 18px;
    padding: 12px;
    box-shadow: 0 5px 18px rgba(70, 110, 170, 0.07);
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="brand">📘 Nova Document Assistant</div>',
    unsafe_allow_html=True
)


# LANGUAGE SELECTION
selected_language = st.selectbox(
    "🌐 Choose your language",
    options=list(LANGUAGES.keys()),
    index=0
)


# NAVIGATION
nav = st.columns(5)

for col, name in zip(
    nav,
    ["Overview", "Documents", "Nova Assist", "History", "Settings"]
):
    with col:
        st.button(name, use_container_width=True)


st.divider()


# MAIN DASHBOARD
left, center, right = st.columns(
    [1.1, 3.4, 1.3],
    gap="medium"
)


# LEFT PANEL - WORKSPACE
with left:

    st.markdown(
        '<div class="small-title">Workspace</div>',
        unsafe_allow_html=True
    )

    st.write("🏠 Home")
    st.write("📄 My Documents")
    st.write("💬 Chat History")
    st.write("⚙️ Settings")

    st.divider()

    st.subheader("Upload Document")

    uploaded_file = st.file_uploader(
        "Choose PDF",
        type=["pdf"]
    )

    if uploaded_file:

        try:
            extracted_text = extract_text_from_pdf(uploaded_file)

            if not extracted_text.strip():
                st.warning("No readable text found in this PDF.")

            else:
                st.session_state["document_text"] = extracted_text
                st.session_state["document_name"] = uploaded_file.name

                st.success("Document uploaded successfully!")

        except Exception as e:
            st.error(f"PDF Error: {e}")

    st.divider()

    st.caption("Nova Document Assistant")
    st.caption("Your intelligent document workspace")


# CENTER PANEL - AI ASSISTANT
with center:

    st.markdown(
        '<div class="small-title">Nova Assistant</div>',
        unsafe_allow_html=True
    )

    st.caption("● Ready to assist you")

    with st.container(border=True):

        if not st.session_state.get("document_text"):

            st.markdown("""
            <div class="welcome">
                <h2> ._. Your Documents </h2>
                <p>
                    Ask || Explore || Understand <br>
                    Our Nova assistant makes every document easier to understand.
                </p>
            </div>
            """, unsafe_allow_html=True)

            st.info("Please upload a PDF from the Workspace panel.")

        else:

            st.success(
                f"Current document: {st.session_state['document_name']}"
            )

            st.subheader("📄 Document Preview")

            with st.expander("View extracted document text"):
                st.text(
                    st.session_state["document_text"][:10000]
                )

            st.markdown("""
            <div class="welcome" style="padding-top:25px;">
                <h2>Ask something about your document</h2>
                <p>Your document is ready for analysis.</p>
            </div>
            """, unsafe_allow_html=True)

            # TEXT QUESTION
            question = st.text_input(
                "Your question",
                placeholder="Ask anything about your PDF...",
                key="user_question"
            )

            # VOICE QUESTION
            st.write("🎤 Or ask using your voice")

            audio_value = st.audio_input(
                "Record your question"
            )

            voice_question = ""

            if audio_value:

                with st.spinner("Converting your voice to text..."):

                    try:
                        voice_question = transcribe_audio(audio_value)

                        if voice_question:
                            st.success("Voice converted successfully!")
                            st.write(
                                "Recognized question:",
                                voice_question
                            )
                        else:
                            st.warning("Could not recognize your voice.")

                    except Exception as e:
                        st.error(f"Voice Error: {e}")

            # ASK AI BUTTON
            if st.button("Ask Nova", use_container_width=True):

                final_question = (
                    question.strip() or voice_question.strip()
                )

                if not final_question:

                    st.warning("Please enter or record a question.")

                else:

                    with st.spinner("Gemini is thinking..."):

                        try:

                            answer = ask_gemini(
                                st.session_state["document_text"],
                                final_question,
                                LANGUAGES[selected_language]
                            )

                            st.subheader("🤖 AI Answer")
                            st.write(answer)

                        except Exception as e:

                            st.error(f"Gemini Error: {e}")


# RIGHT PANEL - AI ACTIVITY
with right:

    st.markdown(
        '<div class="small-title">Nova Activity</div>',
        unsafe_allow_html=True
    )

    st.caption("Your recent activity")

    if st.session_state.get("document_text"):

        st.success("📄 PDF uploaded")
        st.info("Document ready for analysis")
        st.info("💬 Ask questions about your PDF")

    else:

        st.info("📄 Document upload\n\nUpload a PDF to get started.")
        st.info("Document analysis\n\nUnderstand your documents.")
        st.info("💬 Nova conversations\n\nAsk questions about your PDF.")

    st.divider()

    st.caption("Document Assistant v1.0")
