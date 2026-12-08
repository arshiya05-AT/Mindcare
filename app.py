import streamlit as st
import pandas as pd
from datetime import date

# ==================================
# PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="MindCare",
    page_icon="🧠",
    layout="wide"
)

# ==================================
# SESSION STORAGE
# ==================================

if "mood_history" not in st.session_state:
    st.session_state.mood_history = []

# ==================================
# CUSTOM CSS
# ==================================

st.markdown("""
<style>

.stApp {
    background-color: #FBF9FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

[data-testid="stSidebar"] {
    background-color: #F0EAFE;
}

[data-testid="stSidebar"] p {
    color: #51416F;
    font-weight: 500;
}

.hero {
    background: linear-gradient(120deg, #E7DDFB, #FCE4EC, #DFF1FA);
    padding: 55px 30px;
    border-radius: 28px;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    color: #38265B;
    font-size: 46px;
    font-weight: 800;
}

.hero p {
    color: #655477;
    font-size: 18px;
}

.section-title {
    color: #40305D;
    font-size: 28px;
    font-weight: 750;
    margin-top: 25px;
}

.card {
    background: white;
    padding: 24px;
    border-radius: 20px;
    border: 1px solid #EEE7F7;
    min-height: 145px;
    margin-bottom: 15px;
}

.card h3 {
    color: #493568;
    font-size: 19px;
}

.card p {
    color: #77718A;
    font-size: 14px;
}

.quote {
    background: linear-gradient(120deg, #F1E7FF, #FCE7F3);
    padding: 30px;
    border-radius: 22px;
    text-align: center;
    margin-top: 25px;
}

.quote h3 {
    color: #493568;
}

.quote p {
    color: #71617F;
    font-size: 17px;
}

.page-banner {
    background: linear-gradient(120deg, #E8DFFF, #FCE4EC);
    padding: 30px;
    border-radius: 22px;
    margin-bottom: 25px;
}

.page-banner h1 {
    color: #38265B;
}

.footer {
    text-align: center;
    color: #948AA3;
    padding: 30px;
    font-size: 13px;
}

div.stButton > button {
    border-radius: 12px;
    background-color: #8B72B5;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ==================================
# SIDEBAR
# ==================================

st.sidebar.markdown("# 🧠 MindCare")
st.sidebar.caption("Your mental wellness space 💗")

menu = st.sidebar.selectbox(
    "Explore MindCare",
    [
        "Home",
        "Mental Health Awareness",
        "Mental Health Conditions",
        "Mental Health Quiz",
        "Mood Check",
        "Stress Relief",
        "Self-Care",
        "Mood Tracker",
        "Mental Health Myth vs Fact",
        "Help & Support"
    ]
)

st.sidebar.divider()
st.sidebar.info("Take care of your mind. You deserve it. 🌷")


# ==================================
# 1. HOME
# ==================================

if menu == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to MindCare! 🌷</h1>
        <p>
            Welcome to MindCare — your little corner of peace,
            positivity and mental wellness.
        </p>
        <p>
            Take a breath. Slow down.
            You matter more than you know. 💗
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>🌸 Mood Tracker</h3>
            <p>Record your daily emotions and reflect on your feelings.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🌈 Learn & Discover</h3>
            <p>Explore mental health conditions, quizzes and interesting facts.</p>
        </div>
        """, unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>🧘 Stress Relief</h3>
            <p>Relax with breathing exercises and simple calming activities.</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="card">
            <h3>💛 Help & Support</h3>
            <p>Discover ways to find support when you need it.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote">
        <h3>🌷 A little reminder for today</h3>
        <p>
        "You don't have to have everything figured out.
        Growing at your own pace is still growing."
        </p>
        <p>Be kind to yourself. Always. 💗</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h2 class="section-title">
        Your mind deserves care. 💜
    </h2>
    <p>
        Explore MindCare and take small steps towards
        understanding your mental wellness.
    </p>
    """, unsafe_allow_html=True)


# ==================================
# 2. MENTAL HEALTH AWARENESS
# ==================================

elif menu == "Mental Health Awareness":

    st.markdown("""
    <div class="page-banner">
        <h1>🧠 Mental Health Awareness</h1>
        <p>Understanding your mind is the first step
        towards taking care of it.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("What is Mental Health?")

    st.write("""
    Mental health refers to our emotional, psychological
    and social well-being.

    It affects how we think, feel, behave, handle stress,
    make decisions and connect with others.
    """)

    st.divider()

    st.subheader("💜 Why is Mental Health Important?")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="card">
            <h3>🌱 Emotional Well-being</h3>
            <p>Helps us understand and manage our emotions.</p>
        </div>

        <div class="card">
            <h3>📚 Better Learning</h3>
            <p>Supports concentration, memory and decision-making.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="card">
            <h3>🤝 Healthy Relationships</h3>
            <p>Helps us communicate and connect with others.</p>
        </div>

        <div class="card">
            <h3>🌈 Everyday Life</h3>
            <p>Helps us cope with challenges and daily responsibilities.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("🌿 Factors That Affect Mental Health")

    factors = [
        "Family and personal relationships",
        "Academic and work pressure",
        "Financial difficulties",
        "Physical health and sleep",
        "Social environment",
        "Major life changes"
    ]

    for factor in factors:
        st.markdown(f"- {factor}")

    st.divider()

    st.subheader("✨ Healthy Mental Wellness Habits")

    habits = [
        "Maintain a regular sleep schedule.",
        "Stay physically active.",
        "Eat balanced and nutritious meals.",
        "Talk to someone you trust.",
        "Take breaks when feeling overwhelmed.",
        "Spend time doing activities you enjoy."
    ]

    for habit in habits:
        st.markdown(f"💗 {habit}")

    st.info(
        "Remember: Mental health is just as important as physical health. "
        "Seeking support is a positive step."
    )


# ==================================
# 3. MENTAL HEALTH CONDITIONS
# ==================================

elif menu == "Mental Health Conditions":

    st.markdown("""
    <div class="page-banner">
        <h1>🌈 Understanding Mental Health Conditions</h1>
        <p>Learn about common mental health conditions
        and their signs.</p>
    </div>
    """, unsafe_allow_html=True)

    conditions = {

        "Stress": (
            "Stress is the body's response to pressure "
            "or challenging situations.",
            ["Tension", "Irritability", "Sleep difficulties",
             "Difficulty relaxing"]
        ),

        "Anxiety": (
            "Anxiety involves excessive worry or fear "
            "that may affect everyday activities.",
            ["Excessive worrying", "Restlessness",
             "Difficulty concentrating", "Feeling tense"]
        ),

        "Depression": (
            "Depression can involve persistent low mood "
            "or loss of interest in activities.",
            ["Persistent sadness", "Low energy",
             "Changes in sleep", "Loss of interest"]
        ),

        "Panic Attacks": (
            "A panic attack is a sudden episode of intense "
            "fear or discomfort.",
            ["Racing heartbeat", "Sweating",
             "Shaking", "Shortness of breath"]
        ),

        "OCD": (
            "Obsessive-compulsive disorder involves unwanted "
            "recurring thoughts and repetitive behaviours.",
            ["Intrusive thoughts", "Repeated checking",
             "Compulsive behaviours", "Distress"]
        ),

        "Bipolar Disorder": (
            "Bipolar disorder involves episodes of depression "
            "and episodes of mania or hypomania.",
            ["Significant mood changes", "Changes in energy",
             "Changes in sleep", "Changes in activity"]
        )
    }

    selected = st.selectbox(
        "Choose a condition to learn more:",
        list(conditions.keys())
    )

    description, signs = conditions[selected]

    st.markdown(f"### 💜 {selected}")

    st.write(description)

    st.subheader("Common Signs")

    for sign in signs:
        st.markdown(f"- {sign}")

    st.info(
        "These signs alone do not confirm a diagnosis. "
        "Only a qualified professional can provide an assessment."
    )


# ==================================
# 4. MENTAL HEALTH QUIZ
# ==================================

elif menu == "Mental Health Quiz":

    st.markdown("""
    <div class="page-banner">
        <h1>📝 Mental Health Awareness Quiz</h1>
        <p>Test your knowledge and learn something new!</p>
    </div>
    """, unsafe_allow_html=True)

    questions = [

        {
            "question": "1. Is mental health important for overall well-being?",
            "options": ["Yes", "No"],
            "answer": "Yes",
            "explanation": "Mental health is an important part of overall health."
        },

        {
            "question": "2. Which is a healthy way to manage stress?",
            "options": [
                "Ignore every problem",
                "Take a break and relax",
                "Avoid everyone"
            ],
            "answer": "Take a break and relax",
            "explanation": "Relaxation and breaks can help manage everyday stress."
        },

        {
            "question": "3. Who can you approach when you need support?",
            "options": [
                "A trusted person",
                "Nobody",
                "Only social media"
            ],
            "answer": "A trusted person",
            "explanation": "Talking to a trusted person or professional can help."
        },

        {
            "question": "4. Is asking for help a sign of weakness?",
            "options": ["Yes", "No"],
            "answer": "No",
            "explanation": "Seeking support is a positive and courageous step."
        },

        {
            "question": "5. Which habit supports mental wellness?",
            "options": [
                "Ignoring sleep",
                "Regular physical activity",
                "Avoiding all communication"
            ],
            "answer": "Regular physical activity",
            "explanation": "Physical activity can support mental well-being."
        }
    ]

    answers = []

    for i, q in enumerate(questions):

        answer = st.radio(
            q["question"],
            ["Choose an answer"] + q["options"],
            key=f"question_{i}"
        )

        answers.append(answer)

    if st.button("Check My Score"):

        if "Choose an answer" in answers:

            st.warning("Please answer all the questions first.")

        else:

            score = 0

            for i, q in enumerate(questions):

                if answers[i] == q["answer"]:
                    score += 1

            st.success(f"Your score: {score}/5")

            for i, q in enumerate(questions):

                if answers[i] == q["answer"]:
                    st.write(f"✅ Question {i+1}: Correct!")

                else:
                    st.write(
                        f"❌ Question {i+1}: "
                        f"Correct answer: {q['answer']}"
                    )

                st.caption(q["explanation"])

            if score == 5:

                st.balloons()
                st.write("🌟 Amazing! Excellent work!")

            elif score >= 3:

                st.write("💗 Good job! Keep learning.")

            else:

                st.write("🌱 Keep exploring MindCare and try again.")

    st.caption(
        "This is an educational quiz, not a mental health assessment."
    )


# ==================================
# 5. MOOD CHECK
# ==================================

elif menu == "Mood Check":

    st.markdown("""
    <div class="page-banner">
        <h1>💗 How Are You Feeling?</h1>
        <p>Take a moment to check in with yourself.</p>
    </div>
    """, unsafe_allow_html=True)

    mood = st.radio(
        "Choose the emotion that best describes you:",
        [
            "😊 Happy",
            "😌 Calm",
            "😐 Okay",
            "😔 Sad",
            "😟 Anxious",
            "😣 Stressed",
            "😡 Angry"
        ]
    )

    if st.button("Submit My Mood"):

        st.success(f"Thank you for sharing. You selected {mood}.")

        st.info(
            "Every emotion is valid. You do not need to feel "
            "happy all the time. Be kind to yourself. 💗"
        )


# ==================================
# 6. STRESS RELIEF
# ==================================

elif menu == "Stress Relief":

    st.markdown("""
    <div class="page-banner">
        <h1>🧘 Your Stress Relief Corner</h1>
        <p>Pause. Breathe. Give yourself a moment.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🌬️ Simple Relaxation Activities")

    activities = {

        "Deep Breathing": "Breathe in gently and breathe out slowly.",

        "Short Walk": "Take a 5–10 minute walk.",

        "Music": "Listen to music that makes you feel relaxed.",

        "Digital Break": "Keep your phone away for a few minutes.",

        "Journaling": "Write down your thoughts and feelings."
    }

    for name, description in activities.items():

        with st.expander(name):
            st.write(description)

    st.divider()

    st.subheader("🌬️ Guided Breathing Exercise")

    st.write("Follow these gentle steps:")

    st.markdown("""
    **Step 1:** Sit comfortably.

    **Step 2:** Relax your shoulders.

    **Step 3:** Breathe in gently for 4 seconds.

    **Step 4:** Breathe out slowly for 6 seconds.

    **Step 5:** Repeat at a comfortable pace.
    """)

    st.info("Do not force your breathing. Stop if you feel uncomfortable.")

    # BREATHING TIMER

    import time

    if "breathing_elapsed" not in st.session_state:
        st.session_state.breathing_elapsed = 0

    if "breathing_start" not in st.session_state:
        st.session_state.breathing_start = None

    if "breathing_running" not in st.session_state:
        st.session_state.breathing_running = False

    if st.session_state.breathing_running:
        elapsed = st.session_state.breathing_elapsed + (
            time.time() - st.session_state.breathing_start
        )
    else:
        elapsed = st.session_state.breathing_elapsed

    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)

    st.markdown("### ⏱️ Breathing Timer")

    st.markdown(
        f"""
        <div style="background:linear-gradient(120deg,#E7DDFB,#FCE4EC);
        padding:25px;border-radius:20px;text-align:center;">
        <h2 style="color:#493568;">Time Spent Breathing</h2>
        <h1 style="color:#493568;font-size:55px;">
        {minutes:02d}:{seconds:02d}
        </h1>
        <p style="color:#655477;">Minutes : Seconds</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("▶ Start"):
            if not st.session_state.breathing_running:
                st.session_state.breathing_start = time.time()
                st.session_state.breathing_running = True
                st.rerun()

    with col2:
        if st.button("⏸ Pause"):
            if st.session_state.breathing_running:
                st.session_state.breathing_elapsed += (
                    time.time() - st.session_state.breathing_start
                )
                st.session_state.breathing_running = False
                st.rerun()

    with col3:
        if st.button("🔄 Reset"):
            st.session_state.breathing_elapsed = 0
            st.session_state.breathing_start = None
            st.session_state.breathing_running = False
            st.rerun()

    if st.session_state.breathing_running:
        time.sleep(1)
        st.rerun()

    st.divider()

    st.subheader("🌱 Daily Wellness Challenge")

    tasks = [
        "Take a short walk",
        "Drink enough water",
        "Write down your feelings",
        "Talk to someone you trust",
        "Take a relaxing break",
        "Follow a relaxing bedtime routine"
    ]

    completed = []

    for task in tasks:

        completed.append(
            st.checkbox(task, key=f"stress_{task}")
        )

    if st.button("Check My Challenge"):

        total = sum(completed)

        st.success(f"You completed {total} out of 6 activities!")

        st.write("Every small step counts. 💗")


# ==================================
# 7. SELF-CARE
# ==================================

elif menu == "Self-Care":

    st.markdown("""
    <div class="page-banner">
        <h1>🌸 Your Daily Self-Care</h1>
        <p>Small habits. Better days. Healthier you.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("Tick the activities you completed today.")

    activities = [
        "😴 I got enough sleep",
        "💧 I drank enough water",
        "🏃 I did physical activity",
        "🥗 I ate balanced meals",
        "🧘 I took time to relax",
        "💬 I connected with someone"
    ]

    selected = []

    for activity in activities:

        selected.append(
            st.checkbox(activity, key=f"selfcare_{activity}")
        )

    if st.button("Check My Progress"):

        score = sum(selected)

        st.success(f"You completed {score} out of 6 activities!")

        st.progress(score / 6)

        if score == 6:

            st.balloons()
            st.write("🌟 Amazing! You completed everything!")

        elif score >= 3:

            st.write("💗 Great effort! Keep going.")

        else:

            st.write("🌱 Start small. One healthy habit is enough for today.")

    st.caption("Self-care is not about perfection. It is about balance.")


# ==================================
# 8. MOOD TRACKER
# ==================================

elif menu == "Mood Tracker":

    st.markdown("""
    <div class="page-banner">
        <h1>🌿 Your Daily Mood Tracker</h1>
        <p>Pause, reflect and understand your emotions.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("There is no right or wrong way to feel.")

    mood_options = {

        "😊 Happy": 5,
        "😌 Calm": 4,
        "😐 Okay": 3,
        "😔 Sad": 2,
        "😟 Anxious": 2,
        "😣 Stressed": 1,
        "😡 Angry": 1
    }

    selected_date = st.date_input(
        "Select date:",
        value=date.today()
    )

    mood = st.radio(
        "How are you feeling today?",
        list(mood_options.keys())
    )

    reflection = st.text_area(
        "📝 Write a little about your day:",
        placeholder="What has been on your mind today?"
    )

    if st.button("Save My Mood"):

        entry = {
            "Date": str(selected_date),
            "Mood": mood,
            "Reflection": reflection,
            "Rating": mood_options[mood]
        }

        st.session_state.mood_history = [
            item for item in st.session_state.mood_history
            if item["Date"] != str(selected_date)
        ]

        st.session_state.mood_history.append(entry)

        st.success("Your mood entry has been saved! 💗")

    st.divider()

    st.subheader("📊 Your Mood History")

    if st.session_state.mood_history:

        history = pd.DataFrame(
            st.session_state.mood_history
        )

        history = history.sort_values("Date")

        st.dataframe(
            history[["Date", "Mood", "Reflection"]],
            use_container_width=True
        )

        st.subheader("Your Mood Chart")

        chart_data = history.set_index("Date")[["Rating"]]

        st.line_chart(chart_data)

        if st.button("Clear Mood History"):

            st.session_state.mood_history = []
            st.rerun()

    else:

        st.info("Your mood history will appear here after your first entry.")

    st.caption(
        "Mood entries are stored temporarily during the current app session. "
        "They are not permanent or shared with others."
    )


# ==================================
# 9. MENTAL HEALTH MYTH VS FACT
# ==================================

elif menu == "Mental Health Myth vs Fact":

    st.markdown("""
    <div class="page-banner">
        <h1>💡 Myth vs Fact</h1>
        <p>Let's break the stigma surrounding mental health.</p>
    </div>
    """, unsafe_allow_html=True)

    myths = [

        (
            "Mental health problems are a sign of weakness.",
            "MYTH",
            "Mental health challenges can affect anyone. "
            "They are not a sign of weakness."
        ),

        (
            "People with mental health conditions cannot recover.",
            "MYTH",
            "Many people improve with appropriate treatment and support."
        ),

        (
            "Talking about mental health makes things worse.",
            "MYTH",
            "Talking to someone you trust can help you feel supported."
        ),

        (
            "Mental health is as important as physical health.",
            "FACT",
            "Both are important parts of overall well-being."
        ),

        (
            "Seeking professional help is a positive step.",
            "FACT",
            "Mental health professionals can provide guidance and support."
        )
    ]

    for myth in myths:

        statement, answer, fact = myth

        with st.expander(f"💭 {statement}"):

            if answer == "MYTH":

                st.error("❌ MYTH")

            else:

                st.success("✅ FACT")

            st.write(fact)


# ==================================
# 10. HELP AND SUPPORT
# ==================================

elif menu == "Help & Support":

    st.markdown("""
    <div class="page-banner">
        <h1>🤝 You Are Not Alone</h1>
        <p>Asking for help is a sign of strength.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("💗 Talk to Someone You Trust")

    st.write("""
    Consider speaking to a family member, friend,
    teacher or someone you feel comfortable with.
    """)

    st.divider()

    st.subheader("🧑‍⚕️ Professional Support")

    st.write("""
    A qualified psychologist, psychiatrist or counsellor
    can help you understand your feelings and explore
    appropriate support.
    """)

    st.divider()

    st.subheader("🏫 College Support")

    st.write("""
    Students can approach their college counsellor,
    mentor or student-support department.
    """)

    st.divider()

    st.subheader("🇮🇳 Mental Health Support in India")

    st.info("""
    **Tele-MANAS Mental Health Helpline**

    Call: 14416

    A national tele-mental health support service.
    """)

    st.warning("""
    **Emergency:** If someone is in immediate danger,
    contact emergency services at 112 or visit the nearest
    emergency department.
    """)

    st.caption(
        "MindCare is an educational awareness application. "
        "It does not provide diagnosis, treatment or emergency services."
    )