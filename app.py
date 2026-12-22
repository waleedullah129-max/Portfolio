from pathlib import Path
import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Waleedullah | Junior AI & ML Engineer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
PROFILE_IMAGE = BASE_DIR / "assets" / "profile.webp"

# ---------------- STYLES ----------------
st.markdown("""
<style>
    .stApp {
        background: #071610;
        color: #f2fff8;
    }
    .block-container {
        max-width: 1180px;
        padding-top: 1.2rem;
        padding-bottom: 3rem;
    }
    [data-testid="stHeader"] {
        background: rgba(7, 22, 16, 0.95);
    }
    h1, h2, h3 {
        color: #20e6a0 !important;
    }
    p, li, label {
        color: #d5e8de;
    }
    .brand {
        text-align: center;
        padding: 0.3rem 0 0.8rem;
    }
    .brand-name {
        color: #20e6a0;
        font-size: 1.7rem;
        font-weight: 800;
        letter-spacing: 3px;
        margin: 0;
    }
    .brand-sub {
        color: #b7d3c4;
        font-size: 0.78rem;
        letter-spacing: 2px;
        margin: 0.25rem 0 0;
    }
    .eyebrow {
        color: #20e6a0;
        font-weight: 700;
        letter-spacing: 2px;
        font-size: 0.9rem;
    }
    .hero-name {
        color: #f5fff9;
        font-size: clamp(2.4rem, 5vw, 4.2rem);
        font-weight: 850;
        line-height: 1.05;
        margin: 0.3rem 0;
    }
    .hero-role {
        color: #20e6a0;
        font-size: clamp(1.15rem, 2.5vw, 1.65rem);
        font-weight: 650;
        margin: 0.7rem 0;
    }
    .hero-copy {
        color: #c5d9ce;
        font-size: 1.05rem;
        line-height: 1.85;
    }
    .panel {
        background: #10271c;
        border: 1px solid #1d6949;
        border-radius: 16px;
        padding: 1.25rem;
        margin: 0.5rem 0 1rem;
    }
    .panel p {
        margin-bottom: 0.25rem;
    }
    .tag {
        display: inline-block;
        background: #123d2a;
        color: #69f0bd;
        border: 1px solid #236b4b;
        border-radius: 30px;
        padding: 6px 11px;
        margin: 4px 5px 4px 0;
        font-size: 0.82rem;
    }
    div.stButton > button, div.stLinkButton > a {
        background: #20d995;
        color: #06170f !important;
        border: 0;
        border-radius: 9px;
        font-weight: 750;
    }
    div.stButton > button:hover, div.stLinkButton > a:hover {
        background: #62f2bd;
        color: #06170f !important;
    }
    div[role="radiogroup"] {
        justify-content: center;
        gap: 0.35rem;
    }
    div[role="radiogroup"] label {
        background: #10271c;
        border: 1px solid #1d6949;
        border-radius: 9px;
        padding: 0.45rem 0.8rem;
    }
    [data-testid="stImage"] img {
        border: 3px solid #20e6a0;
        border-radius: 20px;
    }
    hr {
        border-color: #1d6949;
    }
    @media (max-width: 700px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ---------------- TOP MENU ----------------
st.markdown("""
<div class="brand">
    <p class="brand-name">WALEEDULLAH</p>
    <p class="brand-sub">JUNIOR AI & MACHINE LEARNING ENGINEER</p>
</div>
""", unsafe_allow_html=True)

pages = ["Home", "About", "Skills", "Projects", "Experience", "Education", "Contact"]
page = st.radio(
    "Navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed",
    key="main_navigation",
)
st.divider()

# ---------------- HOME ----------------
if page == "Home":
    left, right = st.columns([1.35, 1], gap="large", vertical_alignment="center")

    with left:
        st.markdown("<p class='eyebrow'>HELLO, I'M</p>", unsafe_allow_html=True)
        st.markdown('<div class="hero-name">WALEEDULLAH</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="hero-role">Junior AI & Machine Learning Engineer</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            """<p class="hero-copy">
            I build practical intelligent applications using Python,
            Machine Learning, Deep Learning and Generative AI. I enjoy
            turning ideas into useful, real-world technology solutions.
            </p>""",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<span class="tag">Python</span><span class="tag">Machine Learning</span>'
            '<span class="tag">Deep Learning</span><span class="tag">Generative AI</span>'
            '<span class="tag">RAG & LLMs</span>',
            unsafe_allow_html=True,
        )
        st.write("")
        st.link_button("View GitHub Profile", "https://github.com/waleedullah129-max")

    with right:
        if PROFILE_IMAGE.is_file():
            st.image(str(PROFILE_IMAGE), caption="Waleedullah", use_container_width=True)
        else:
            st.warning(
                "Profile photo not found. Put your photo at "
                "`assets/profile.webp` next to app.py."
            )

    st.divider()
    st.subheader("Welcome to My Portfolio")
    st.write(
        "Explore my technical skills, AI/ML projects, internship experience "
        "and education. I am continuously learning and building practical solutions."
    )

# ---------------- ABOUT ----------------
elif page == "About":
    st.title("About Me")
    st.write(
        "I am a Junior AI & Machine Learning Engineer interested in building "
        "intelligent applications and practical machine learning solutions. "
        "My areas of interest include Machine Learning, Deep Learning, NLP, "
        "Generative AI, Large Language Models and Retrieval-Augmented Generation."
    )
    st.markdown('<div class="panel"><h3>Career Goal</h3><p>To grow as a professional AI/ML Engineer and contribute to useful, impactful technology products.</p></div>', unsafe_allow_html=True)

# ---------------- SKILLS ----------------
elif page == "Skills":
    st.title("Technical Skills")
    skills = [
        ("Programming", "Python, HTML, CSS, JavaScript"),
        ("Data Science", "NumPy, Pandas, Matplotlib, Seaborn"),
        ("Machine Learning", "Scikit-learn, XGBoost"),
        ("Deep Learning", "TensorFlow, Keras, PyTorch"),
        ("AI & Generative AI", "NLP, RAG, LLMs, LangChain"),
        ("Backend & Apps", "FastAPI, Flask, Streamlit"),
        ("Database", "PostgreSQL, SQL"),
        ("Tools & Deployment", "Git, GitHub, MLflow, Docker"),
    ]
    for title, details in skills:
        st.markdown(
            f'<div class="panel"><h3>{title}</h3><p>{details}</p></div>',
            unsafe_allow_html=True,
        )

# ---------------- PROJECTS ----------------
elif page == "Projects":
    st.title("Featured Projects")
    projects = [
        (
            "Clinical AI Hospital Intelligence",
            "Clinical AI prototype for hospital intelligence and patient risk assessment.",
            "https://clinicalaihaspitalintelligence-og59minxptvobgcyfxjq8o.streamlit.app/",
        ),
        (
            "Predictive Maintenance Platform",
            "Machine learning platform for estimating equipment remaining useful life.",
            "https://predictive-maintenance-platformgit-ndpgr3lzgcffvjxb3hrz2v.streamlit.app/",
        ),
        (
            "Wale AI Voice Assistant",
            "AI-powered voice assistant for interactive conversations.",
            "https://wale-ai-voice-assistant-7ynklppy7mrcjv68ftjgev.streamlit.app/",
        ),
        (
            "PDF RAG Question Answering",
            "Document question-answering project using Retrieval-Augmented Generation and Pinecone.",
            None,
        ),
    ]
    for title, description, url in projects:
        st.markdown(
            f'<div class="panel"><h3>{title}</h3><p>{description}</p></div>',
            unsafe_allow_html=True,
        )
        if url:
            st.link_button("Open Live Demo", url)

# ---------------- EXPERIENCE ----------------
elif page == "Experience":
    st.title("Professional Experience")
    st.markdown("""
    <div class="panel">
        <h3>Machine Learning Intern</h3>
        <p><strong>Ezitech Software House</strong></p>
        <p>Rawalpindi / Islamabad, Pakistan</p>
        <p>2 July 2026 – 1 October 2026</p>
        <p>Practical internship experience in machine learning and AI application development.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- EDUCATION ----------------
elif page == "Education":
    st.title("Education & Training")
    education = [
        ("F.Sc Computer Science", "Karak Smart School & College"),
        ("Generative AI Training", "Arfa Karim Technology Incubator, Peshawar"),
        ("Diploma in Information Technology", "Afkar Computer Academy, Bannu"),
        ("Web Design Training", "Excel Learner Academy, Peshawar"),
    ]
    for title, institute in education:
        st.markdown(
            f'<div class="panel"><h3>{title}</h3><p>{institute}</p></div>',
            unsafe_allow_html=True,
        )

# ---------------- CONTACT ----------------
elif page == "Contact":
    st.title("Let's Connect")
    st.write(
        "I am interested in AI/ML opportunities, internships and "
        "collaborations. Feel free to reach out."
    )
    st.markdown("""
    <div class="panel">
        <h3>Email</h3>
        <p>waleedullah129@gmail.com</p>
        <h3>Phone / WhatsApp</h3>
        <p>03345356129</p>
        <h3>GitHub</h3>
        <p>github.com/waleedullah129-max</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("Open GitHub", "https://github.com/waleedullah129-max")

# ---------------- FOOTER ----------------
st.divider()
st.markdown(
    '<p style="text-align:center;color:#8fb5a0;">© 2026 Waleedullah | '
    'Building the Future with Artificial Intelligence.</p>',
    unsafe_allow_html=True,
)
