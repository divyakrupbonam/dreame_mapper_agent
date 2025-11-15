import streamlit as st

from dream_mapper_agent.tools.theme_analyzer import (
    analyze_dream,
    DreamAnalysisInput
)
from dream_mapper_agent.tools.emotion_analyzer import analyze_emotion
from dream_mapper_agent.tools.archetype_detector import detect_archetypes

st.title("🌙 Dream Mapper AI")
st.write("Log your dreams, analyze patterns, detect archetypes, and get insights!")

# Initialize session state
if "last_dream" not in st.session_state:
    st.session_state.last_dream = ""

# 1️⃣ Log a dream
st.header("Log a Dream")
dream_text = st.text_area("Describe your dream here:")

if st.button("Log Dream"):
    st.session_state.last_dream = dream_text
    st.success("✅ Dream logged!")

# 2️⃣ Analyze the last dream
st.header("Analyze Dream")

if st.button("Analyze Dream"):
    if not st.session_state.last_dream:
        st.warning("⚠️ No dream logged yet! Please log a dream first.")
    else:
        # Create proper input object for analyzer tools
        dream_input = DreamAnalysisInput(
            dream_text=st.session_state.last_dream
        )

        # Extract themes and emotions
        dream_data = {
            "themes": analyze_dream(dream_input),
            "emotions": analyze_emotion(dream_input)
        }

        # Detect archetypes
        result = detect_archetypes(dream_data)

        # Display results
        st.subheader("Archetypes Detected")
        st.write(result["archetypes"])

        st.subheader("Explanation")
        st.write(result["explanation"])

        st.subheader("Themes & Emotions")
        st.write(f"Themes: {dream_data['themes']}")
        st.write(f"Emotions: {dream_data['emotions']}")

# Optional: show last logged dream
if st.session_state.last_dream:
    st.info(f"💡 Last logged dream: {st.session_state.last_dream}")
