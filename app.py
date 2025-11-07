import streamlit as st
import random
from streamlit_mic_recorder import speech_to_text

# --- Page Config ---
st.set_page_config(page_title="SimuLearn - Conversational AI Coach", page_icon="🎧")

st.title("🎧 SimuLearn - Conversational AI Coach")
st.write("Practice short German conversations and get instant AI-powered feedback.")

# Initialize session state
if "attempts" not in st.session_state:
    st.session_state.attempts = []

# Step 1: Scenario selection
scenario = st.selectbox("Choose a Scenario", ["Small Talk", "Grocery Shopping"])

# Step 2: Display prompt
if scenario == "Small Talk":
    prompt = "Wie geht es Ihnen?"  # How are you?
    ideal_response = "Mir geht es gut."
elif scenario == "Grocery Shopping":
    prompt = "Was möchten Sie kaufen?"  # What would you like to buy?
    ideal_response = "Ich möchte ein Kilo Äpfel, bitte."

st.subheader(f"🗣️ Prompt: {prompt}")

# Step 3: Choose input mode
input_mode = st.radio("Choose Input Mode:", ["Type", "Speak"])

if input_mode == "Type":
    response = st.text_input("Your Response:")
else:
    st.write("🎤 Click below and start speaking German!")
    response = speech_to_text(language="de-DE", just_once=True, use_container_width=True, key="STT")

# Step 4: Feedback Logic
def generate_feedback(user_response):
    """Simulate AI feedback for grammar, pronunciation, and vocabulary."""
    grammar_score = random.randint(70, 95)
    pronunciation_score = random.randint(65, 95)
    vocab_score = random.randint(60, 95)
    overall = round((grammar_score + pronunciation_score + vocab_score) / 3, 1)

    if "gut" in user_response.lower() and "mir" not in user_response.lower():
        tip = "Try saying 'Mir geht’s gut' instead of just 'gut'."
    elif "äpfel" not in user_response.lower() and scenario == "Grocery Shopping":
        tip = "Try including what you want to buy, e.g., 'Ich möchte ein Kilo Äpfel, bitte.'"
    else:
        tip = "Great! Keep practicing complete sentences for fluency."

    return grammar_score, pronunciation_score, vocab_score, overall, tip

if response:
    st.subheader("💬 Your Response:")
    st.write(response)

    grammar, pronunciation, vocab, overall, tip = generate_feedback(response)

    st.subheader("💡 Feedback Summary")
    st.write(f"**Grammar:** {grammar}%")
    st.write(f"**Pronunciation:** {pronunciation}%")
    st.write(f"**Vocabulary:** {vocab}%")
    st.markdown(f"**Overall Score:** 🎯 {overall}%")
    st.info(tip)

    # Track attempts
    st.session_state.attempts.append(overall)
    if len(st.session_state.attempts) > 3:
        st.session_state.attempts.pop(0)

    # Show chart for progress
    st.subheader("📈 Last 3 Attempts")
    st.line_chart(st.session_state.attempts)

# Retry button
if st.button("🔁 Try Again"):
    st.experimental_rerun()
