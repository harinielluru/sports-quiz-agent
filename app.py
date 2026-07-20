import streamlit as st
from src.generator import generate_quiz

st.set_page_config(
    page_title="AI Sports Quiz Generator",
    page_icon="🏆",
    layout="wide"
)

# -------------------------
# Session State
# -------------------------
if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "score" not in st.session_state:
    st.session_state.score = 0

if "sport" not in st.session_state:
    st.session_state.sport = "Cricket"

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"


# -------------------------
# Functions
# -------------------------
def reset_quiz():
    st.session_state.quiz = []
    st.session_state.submitted = False
    st.session_state.score = 0


# -------------------------
# Header
# -------------------------
st.title("🏆 AI-Powered Sports Quiz Generator")

st.markdown("""
Generate sports quizzes using:

- 📚 ChromaDB
- 🌐 DuckDuckGo Search
- 🤖 Gemini
- 🧠 Retrieval-Augmented Generation (RAG)
""")

st.divider()

# -------------------------
# Sidebar
# -------------------------
with st.sidebar:

    st.header("Quiz Settings")

    sport = st.selectbox(
        "Choose Sport",
        [
            "Cricket",
            "Football",
            "Basketball",
            "Tennis",
            "Badminton"
        ],
        index=[
            "Cricket",
            "Football",
            "Basketball",
            "Tennis",
            "Badminton"
        ].index(st.session_state.sport)
    )

    difficulty = st.selectbox(
        "Difficulty",
        [
            "Easy",
            "Medium",
            "Hard"
        ],
        index=[
            "Easy",
            "Medium",
            "Hard"
        ].index(st.session_state.difficulty)
    )

    st.write("")

    if st.button("🎯 Generate Quiz", use_container_width=True):

        with st.spinner("Generating Quiz..."):

            quiz = generate_quiz(sport, difficulty)

        if not isinstance(quiz, list):

            st.error("Quiz generation failed.")
            st.stop()

        if len(quiz) == 0:

            st.error("No questions generated.")
            st.stop()

        st.session_state.quiz = quiz
        st.session_state.sport = sport
        st.session_state.difficulty = difficulty
        st.session_state.submitted = False
        st.session_state.score = 0

        st.success("Quiz Generated Successfully!")

    if st.button("🔄 Reset", use_container_width=True):
        reset_quiz()
        st.rerun()

# -------------------------
# Main Area
# -------------------------
if len(st.session_state.quiz) == 0:

    st.info("👈 Select a sport and click **Generate Quiz**.")

else:

    st.subheader(
        f"{st.session_state.sport} Quiz ({st.session_state.difficulty})"
    )

    answers = {}

    for i, question in enumerate(st.session_state.quiz):

        st.markdown("---")

        st.markdown(f"### Q{i+1}. {question['question']}")

        answers[i] = st.radio(
            "Choose your answer",
            question["options"],
            key=f"q{i}"
        )

    st.markdown("")

    if st.button("✅ Submit Quiz", use_container_width=True):

        score = 0

        for i, question in enumerate(st.session_state.quiz):

            if answers[i] == question["answer"]:
                score += 1

        st.session_state.score = score
        st.session_state.submitted = True

        st.rerun()

# -------------------------
# Results
# -------------------------
if st.session_state.submitted:

    st.divider()

    total = len(st.session_state.quiz)

    percentage = (st.session_state.score / total) * 100

    st.success(
        f"🏆 Score : {st.session_state.score} / {total}"
    )

    st.progress(percentage / 100)

    st.write(f"### Percentage : {percentage:.0f}%")

    st.divider()

    st.subheader("Answer Review")

    for i, question in enumerate(st.session_state.quiz):

        st.markdown("---")

        user_answer = st.session_state.get(f"q{i}")

        correct_answer = question["answer"]

        if user_answer == correct_answer:
            st.success(f"Question {i+1} ✔ Correct")
        else:
            st.error(f"Question {i+1} ✘ Incorrect")

        st.write("**Question**")
        st.write(question["question"])

        st.write("**Your Answer**")
        st.write(user_answer)

        st.write("**Correct Answer**")
        st.write(correct_answer)

        st.info(question["explanation"])

# -------------------------
# Footer
# -------------------------
st.divider()

st.caption(
    "Built with ❤️ using Streamlit, ChromaDB, DuckDuckGo Search and Gemini"
)