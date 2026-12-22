
import streamlit as st
from notes.notes_engine import render_notes
# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="STUDYNEST | Java Learning Platform",
    page_icon="S",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

if "nav" not in st.session_state:
    st.session_state.nav = "Home"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "student_name" not in st.session_state:
    st.session_state.student_name = "Guest"


def set_page(page):
    st.session_state.nav = page


# ---------------- THEME COLORS ----------------

if st.session_state.theme == "Dark":
    bg = "#0B1020"
    sidebar = "#11182B"
    card = "#151F35"
    text = "#F1F5F9"
    muted = "#A7B2C5"
    border = "#293650"
else:
    bg = "#F5F7FC"
    sidebar = "#FFFFFF"
    card = "#FFFFFF"
    text = "#172033"
    muted = "#64748B"
    border = "#DCE3EF"


# ---------------- CUSTOM CSS ----------------

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {{
    background: {bg};
    color: {text};
    font-family: 'DM Sans', sans-serif;
}}

[data-testid="stSidebar"] {{
    background: {sidebar};
    border-right: 1px solid {border};
}}

[data-testid="stSidebar"] * {{
    color: {text};
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}}

.brand-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(42px, 7vw, 76px);
    font-weight: 800;
    text-align: center;
    letter-spacing: 5px;
    background: linear-gradient(90deg, #8B5CF6, #38BDF8, #A78BFA);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: gradientMove 4s linear infinite;
}}

.brand-subtitle {{
    text-align: center;
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 4px;
    color: {muted};
    margin-top: 8px;
}}

.brand-line {{
    width: 100px;
    height: 4px;
    border-radius: 10px;
    margin: 22px auto;
    background: linear-gradient(90deg, #8B5CF6, #38BDF8);
}}

.brand-caption {{
    text-align: center;
    color: {muted};
    letter-spacing: 3px;
    font-size: 12px;
    margin-bottom: 24px;
}}

.hero {{
    background: linear-gradient(120deg, #182442, #30245B, #183B58);
    padding: 42px 35px;
    border-radius: 22px;
    margin-top: 25px;
    margin-bottom: 25px;
    animation: fadeUp 0.8s ease;
}}

.hero h1 {{
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px, 4vw, 45px);
    font-weight: 800;
    line-height: 1.2;
}}

.hero p {{
    color: #D1D9EA;
    font-size: 16px;
    line-height: 1.8;
}}

.tag {{
    display: inline-block;
    color: #E9D5FF;
    background: #ffffff18;
    border: 1px solid #ffffff30;
    padding: 7px 13px;
    border-radius: 30px;
    margin: 5px 5px 0 0;
    font-size: 12px;
}}

.section-title {{
    color: {text};
    font-family: 'Space Grotesk', sans-serif;
    font-size: 25px;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 15px;
}}

.metric-card {{
    background: {card};
    border: 1px solid {border};
    border-radius: 16px;
    padding: 22px 15px;
    text-align: center;
    min-height: 130px;
    transition: transform 0.25s ease, border 0.25s ease;
}}

.metric-card:hover, .module-card:hover {{
    transform: translateY(-5px);
    border-color: #8B5CF6;
}}

.metric-number {{
    font-size: 29px;
    font-weight: 800;
    color: #A78BFA;
}}

.metric-label {{
    font-size: 14px;
    color: {text};
    font-weight: 700;
    margin-top: 5px;
}}

.metric-desc {{
    font-size: 12px;
    color: {muted};
    margin-top: 5px;
}}

.module-card {{
    background: {card};
    border: 1px solid {border};
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 12px;
    transition: all 0.25s ease;
}}

.module-card h3 {{
    color: {text};
    font-size: 18px;
    margin-bottom: 10px;
}}

.module-card p {{
    color: {muted};
    font-size: 14px;
    line-height: 1.6;
}}

.footer {{
    text-align: center;
    color: {muted};
    border-top: 1px solid {border};
    padding-top: 22px;
    margin-top: 40px;
    font-size: 13px;
}}

@keyframes gradientMove {{
    0% {{ background-position: 0% center; }}
    100% {{ background-position: 200% center; }}
}}

@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(18px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

.stButton > button {{
    border-radius: 10px;
    font-weight: 600;
    border: 1px solid #8B5CF6;
}}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:15px 0;">
        <div style="font-size:27px;font-weight:800;letter-spacing:2px;">
            STUDYNEST
        </div>
        <div style="font-size:11px;letter-spacing:2px;color:#A78BFA;">
            JAVA LEARNING PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Appearance")

    theme_choice = st.radio(
        "Select theme",
        ["Dark", "Light"],
        index=["Dark", "Light"].index(st.session_state.theme),
        key="theme_choice"
    )

    if theme_choice != st.session_state.theme:
        st.session_state.theme = theme_choice
        st.rerun()

    st.divider()

    st.markdown("### Main Menu")

    pages = [
        "Home",
        "Java Notes",
        "Practical Lab",
        "Assignments",
        "MCQ Quiz",
        "My Progress",
        "Login / Logout",
        "About Project"
    ]

    for page in pages:
        st.button(
            page,
            key="nav_" + page,
            use_container_width=True,
            type="primary" if st.session_state.nav == page else "secondary",
            on_click=set_page,
            args=(page,)
        )

    st.divider()

    if st.session_state.logged_in:
        st.markdown(f"**Welcome, {st.session_state.student_name}**")
    else:
        st.caption("Browsing as Guest")

    st.caption("Developed by Sanya Katiyar")


# ---------------- HOME PAGE ----------------

if st.session_state.nav == "Home":

    st.markdown("""
    <div class="brand-title">STUDYNEST</div>

    <div class="brand-subtitle">
        JAVA WITH SANYA KATIYAR
    </div>

    <div class="brand-line"></div>

    <div class="brand-caption">
        LEARN &nbsp; • &nbsp; CODE &nbsp; • &nbsp;
        PRACTICE &nbsp; • &nbsp; GROW
    </div>

    <div style="text-align:center;color:#A78BFA;
    font-weight:700;letter-spacing:2px;font-size:12px;">
        YOUR COMPLETE JAVA LEARNING SPACE
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <h1>
            Learn Java. Write Code.<br>
            Build Confidence.
        </h1>
        <p>
            Explore complete Java notes, understand programming
            concepts, practise real Java programs, solve assignments
            and track your learning journey from basic to advanced.
        </p>
        <span class="tag">BCA Syllabus</span>
        <span class="tag">Notes + Practical Lab</span>
        <span class="tag">Basic to Advanced</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Your Learning Space</div>',
                unsafe_allow_html=True)

    metrics = st.columns(4)

    metric_data = [
        ("05", "Learning Units", "Complete syllabus"),
        ("23+", "Learning Modules", "Chapter-wise learning"),
        ("24/7", "Practice Access", "Learn anytime"),
        ("Unlimited", "Code Practice", "Learn by doing")
    ]

    for col, item in zip(metrics, metric_data):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{item[0]}</div>
                <div class="metric-label">{item[1]}</div>
                <div class="metric-desc">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Explore Your Learning Space</div>',
        unsafe_allow_html=True
    )

    modules = [
        ("Java Notes", "Complete chapter-wise notes, explanations and Java examples."),
        ("MCQ Quiz", "Test your knowledge with interactive quizzes."),
        ("Practical Lab", "Write, compile and execute Java programs."),
        ("My Progress", "Track completed lessons and performance."),
        ("Assignments", "Unit-wise programming tasks and practical questions."),
        ("About Project", "Explore the platform and its technologies.")
    ]

    for row in range(0, 6, 3):
        cols = st.columns(3)
        for col, module in zip(cols, modules[row:row + 3]):
            with col:
                st.markdown(f"""
                <div class="module-card">
                    <h3>{module[0]}</h3>
                    <p>{module[1]}</p>
                </div>
                """, unsafe_allow_html=True)

                st.button(
                    "Explore " + module[0],
                    key="explore_" + module[0],
                    use_container_width=True,
                    on_click=set_page,
                    args=(module[0],)
                )

    st.markdown("""
    <div class="footer">
        Start your Java journey today. Learn concepts, practise
        programs and improve every day!
        <br><br>
        STUDYNEST | Developed by Sanya Katiyar
    </div>
    """, unsafe_allow_html=True)


# ---------------- OTHER PAGES ----------------

elif st.session_state.nav == "Java Notes":

    render_notes()

elif st.session_state.nav == "Practical Lab":

    st.title("Practical Lab")
    st.write("Write, compile and execute Java programs.")
    st.info("Java compiler integration will be added in the next development step.")

elif st.session_state.nav == "Assignments":

    st.title("Java Assignments")
    st.write("Unit-wise programming assignments and practical questions.")
    st.info("Assignments will be added unit by unit.")

elif st.session_state.nav == "MCQ Quiz":

    st.title("Java MCQ Quiz")
    st.write("Test your Java programming knowledge.")
    st.info("Interactive quizzes will be developed next.")

elif st.session_state.nav == "My Progress":

    st.title("My Learning Progress")
    st.write("Track your lessons, quiz scores and practice activity.")
    st.info("Progress tracking will be connected to the database later.")

elif st.session_state.nav == "Login / Logout":

    st.title("Student Login")

    if not st.session_state.logged_in:

        with st.form("login_form"):
            name = st.text_input("Enter your name")
            email = st.text_input("Enter your email")
            submitted = st.form_submit_button("Login")

            if submitted:
                if name.strip() and email.strip():
                    st.session_state.student_name = name.strip()
                    st.session_state.logged_in = True
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.warning("Please enter your name and email.")

    else:
        st.success(f"You are logged in as {st.session_state.student_name}")

        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.student_name = "Guest"
            st.rerun()

elif st.session_state.nav == "About Project":

    st.title("About STUDYNEST")

    st.write("""
    STUDYNEST is a Java Learning Platform developed by Sanya Katiyar.

    The purpose of this project is to provide students with one
    learning space for Java theory, practical programming,
    assignments, quizzes and progress tracking.
    """)

    st.subheader("Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Java
    - SQLite (planned for database management)
    - HTML and CSS
    """)
