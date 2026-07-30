import streamlit as st

from api import (
    chat,
    upload,
    history,
    documents,
    clear_history,
)

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🤖",
)

st.title("🤖 AI Research Assistant")

# ======================================
# Session State
# ======================================

if "show_history" not in st.session_state:
    st.session_state.show_history = False

# ======================================
# Upload PDF
# ======================================

st.header("Upload PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF",
    type=["pdf"],
)

if uploaded_file:

    if st.button("Upload PDF"):

        with st.spinner("Uploading..."):

            result = upload(uploaded_file)

        if result.get("success"):
            st.success(result.get("message", "PDF uploaded successfully."))
        else:
            st.error(
                result.get("detail")
                or result.get("message")
                or "Upload failed."
            )

# ======================================
# Chat
# ======================================

st.header("Ask a Question")

question = st.text_input("Question")

if st.button("Ask"):

    if question.strip():

        with st.spinner("Thinking..."):

            response = chat(question)

        if "answer" in response:

            st.subheader("Answer")
            st.write(response["answer"])

        else:

            st.error(
                response.get(
                    "detail",
                    "Unable to get a response from the backend."
                )
            )

# ======================================
# Uploaded Documents
# ======================================

st.header("Uploaded Documents")

if st.button("Documents"):

    result = documents()

    docs = result.get("documents", [])

    if not docs:
        st.info("No uploaded documents.")

    else:

        for doc in docs:
            st.write(f"📄 {doc}")

# ======================================
# Chat History
# ======================================

st.header("Chat History")

if st.button("History"):
    st.session_state.show_history = True

if st.session_state.show_history:

    conversations = history()

    if not conversations:

        st.info("No conversations yet.")
        st.session_state.show_history = False

    else:

        for item in conversations:

            st.markdown(f"**Question:** {item['question']}")
            st.markdown(f"**Answer:** {item['answer']}")
            st.caption(item["timestamp"])
            st.divider()

        if st.button("Clear Chat"):

            result = clear_history()

            if result.get("message"):

                st.success(result["message"])

                st.session_state.show_history = False

                st.rerun()

            else:

                st.error("Failed to clear history.")
