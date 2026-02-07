#main.py
# main.py
import streamlit as st
from components.sidebar import sidebar_ui
from components.chat_ui import chat_ui
from components.pdf_handler import handle_pdf_upload
from rl.controller import RLController

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="Adaptive StudyBuddy (Phase 5)",
    page_icon="🧠",
    layout="wide"
)

# ---------------------------------
# Session State Initialization
# ---------------------------------

# Content
st.session_state.setdefault("pdf_content", None)
st.session_state.setdefault("user_focus", "")

# Learner signals
st.session_state.setdefault("learning_level", "Beginner")
st.session_state.setdefault("interaction_count", 0)
st.session_state.setdefault("stress_score", 0)
st.session_state.setdefault("last_user_query", "")
st.session_state.setdefault("last_normalized_score", 0.5)

# Adaptive controls
st.session_state.setdefault("summary_level", "medium")
st.session_state.setdefault("quiz_difficulty", "medium")

# Phase flags
st.session_state.setdefault("phase2_enabled", False)

# ---------------------------------
# RL Controller (SINGLE SOURCE OF TRUTH)
# ---------------------------------
if "rl_controller" not in st.session_state:
    st.session_state.rl_controller = RLController(
        enabled=st.session_state.phase2_enabled
    )

# ---------------------------------
# Sidebar (EXPERIMENT TOGGLE)
# ---------------------------------
selected_mode, selected_sub_mode = sidebar_ui()

with st.sidebar:
    st.markdown("### ⚙️ Experimental Controls")

    new_toggle = st.toggle(
        "Enable Phase-2 RL Adaptation",
        value=st.session_state.phase2_enabled
    )

    # 🔁 Sync toggle → controller
    if new_toggle != st.session_state.phase2_enabled:
        st.session_state.phase2_enabled = new_toggle
        st.session_state.rl_controller.enabled = new_toggle

# ---------------------------------
# Header
# ---------------------------------
st.title("🧠 Adaptive StudyBuddy")
st.caption(
    "Phase-5 Research Prototype — Rule-based baseline vs PPO-driven adaptive learning "
    "with learner modeling, stress awareness, and logged evaluation."
)

st.divider()

# ---------------------------------
# PDF Upload
# ---------------------------------
st.markdown("### 📚 Upload Study Material (Optional)")

pdf_text, user_focus, summarize_clicked = handle_pdf_upload()

if summarize_clicked and pdf_text:
    st.session_state.pdf_content = pdf_text
    st.session_state.user_focus = user_focus

    # 🔄 Reset learner session (IMPORTANT for experiments)
    st.session_state.interaction_count = 0
    st.session_state.stress_score = 0
    st.session_state.last_user_query = ""
    st.session_state.last_normalized_score = 0.5

    st.success("New learning session initialized.")

st.divider()

# ---------------------------------
# Chat Interface (USER INTERACTS HERE)
# ---------------------------------
chat_ui(
    selected_mode=selected_mode,
    selected_sub_mode=selected_sub_mode
)

# ---------------------------------
# 🔑 PHASE-5 RL / BASELINE STEP
# ---------------------------------
# MUST be called AFTER interaction_count changes
if st.session_state.interaction_count > 0:
    try:
        st.session_state.rl_controller.step(st.session_state)
    except Exception:
        # Phase-5 safety rule
        st.warning("⚠️ Adaptive step skipped (safe fallback).")

# ---------------------------------
# Research Transparency Panel
# ---------------------------------
with st.expander("📊 Learning Session Information"):
    st.markdown("### Learner Model")
    st.write("• Learning Level:", st.session_state.learning_level)
    st.write("• Interactions:", st.session_state.interaction_count)
    st.write("• Stress Indicator:", st.session_state.stress_score)

    st.markdown("### System Controls")
    st.write("• Summary Depth:", st.session_state.summary_level)
    st.write("• Quiz Difficulty:", st.session_state.quiz_difficulty)

    st.markdown("### Experimental Status")
    st.write(
        "• RL Adaptation:",
        "✅ Enabled" if st.session_state.phase2_enabled else "⛔ Disabled"
    )
