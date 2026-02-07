# components/sidebar.py

import streamlit as st


def sidebar_ui():
    st.sidebar.title("📌 Study Modes")

    mode = st.sidebar.radio(
        "Select Learning Mode",
        [
            "💡 Explainer",
            "📰 Summarizer",
            "🧩 Quizzer"
        ]
    )

    sub_mode = None

    if mode == "🧩 Quizzer":
        sub_mode = st.sidebar.radio(
            "Quiz Options",
            [
                "📝 Generate Questions",
                "📖 Solve Questions",
                "✅ Evaluate Answers"
            ]
        )

    return mode, sub_mode

