# components/chat_ui.py

import streamlit as st

from core.explainer import explain_concept
from core.summarizer import summarize_text
from core.quizzer import (
    generate_questions,
    solve_questions,
    evaluate_answers
)


def summarize_context(messages, limit=3):
    recent = messages[-2 * limit:]
    return "\n".join(
        f"{m['role'].capitalize()}: {m['content']}"
        for m in recent
    )


def chat_ui(selected_mode, selected_sub_mode=None):
    """
    Phase-5 Chat Interface
    - UI only
    - Emits learner signals
    - NO RL logic
    """

    # --------------------------------------------------
    # Session defaults
    # --------------------------------------------------
    st.session_state.setdefault("interaction_count", 0)
    st.session_state.setdefault("stress_score", 0)
    st.session_state.setdefault("messages", [])

    summary_level = st.session_state.get("summary_level", "medium")
    quiz_difficulty = st.session_state.get("quiz_difficulty", "medium")
    learning_level = st.session_state.get("learning_level", "Beginner")

    # --------------------------------------------------
    # Header
    # --------------------------------------------------
    header = f"💬 StudyBuddy — {selected_mode}"
    if selected_sub_mode:
        header += f" | {selected_sub_mode}"
    st.subheader(header)

    # --------------------------------------------------
    # Display chat history
    # --------------------------------------------------
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # --------------------------------------------------
    # User input
    # --------------------------------------------------
    user_input = st.chat_input("Type your message here…")
    if not user_input:
        return

    # Log user interaction
    st.session_state.interaction_count += 1
    st.session_state.last_user_query = user_input

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    context = summarize_context(st.session_state.messages[:-1])

    # --------------------------------------------------
    # Assistant response
    # --------------------------------------------------
    assistant_response = ""

    with st.chat_message("assistant"):
        with st.spinner("🤖 StudyBuddy is thinking…"):

            try:
                if selected_mode == "💡 Explainer":
                    assistant_response = explain_concept(
                        concept=user_input,
                        chat_context=context,
                        learner_level=learning_level
                    )

                elif selected_mode == "📰 Summarizer":
                    pdf_content = st.session_state.get("pdf_content")

                    assistant_response = summarize_text(
                        content=pdf_content or user_input,
                        chat_context=context,
                        summary_level=summary_level,
                        extra_instruction=user_input if pdf_content else None
                    )

                elif selected_mode == "🧩 Quizzer":

                    if selected_sub_mode == "📝 Generate Questions":
                        assistant_response = generate_questions(
                            content=user_input,
                            difficulty=quiz_difficulty,
                            chat_context=context
                        )

                    elif selected_sub_mode == "📖 Solve Questions":
                        assistant_response = solve_questions(
                            questions_text=user_input,
                            chat_context=context
                        )

                    elif selected_sub_mode == "✅ Evaluate Answers":
                        try:
                            questions, answers = user_input.split("---")
                        except ValueError:
                            questions, answers = user_input, ""

                        evaluation = evaluate_answers(
                            questions_text=questions.strip(),
                            user_answers=answers.strip(),
                            chat_context=context
                        )

                        assistant_response = evaluation.get(
                            "raw_feedback", ""
                        )
                        st.session_state.last_normalized_score = evaluation.get(
                            "normalized_score", 0.5
                        )

                else:
                    assistant_response = "⚠️ Unknown mode selected."

            except Exception as e:
                assistant_response = f"❌ Error: {str(e)}"

        st.markdown(assistant_response)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_response}
    )

    # --------------------------------------------------
    # Feedback (Stress Signal)
    # --------------------------------------------------
    st.markdown("**Was this response helpful?**")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("👍 Helpful", key=f"helpful_{st.session_state.interaction_count}"):
            st.success("Thanks for your feedback!")

    with col2:
        if st.button("👎 Not Helpful", key=f"not_helpful_{st.session_state.interaction_count}"):
            st.session_state.stress_score += 1
            st.info("Feedback noted — adapting.")
