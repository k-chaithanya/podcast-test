import streamlit as st

st.set_page_config(
    page_title="Chaithanya Kesulappagari | Java Developer",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------- CUSTOM STYLING -----------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #0b1020;
        --panel: #121a2e;
        --panel2: #17223a;
        --text: #edf2ff;
        --muted: #aab6d3;
        --accent: #73e0c1;
        --accent2: #8da8ff;
    }
    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(circle at 12% 8%, rgba(115,224,193,.13), transparent 27%),
          radial-gradient(circle at 90% 20%, rgba(141,168,255,.13), transparent 25%),
          var(--bg);
        color: var(--text);
    }
    .block-container {
        max-width: 1120px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }
    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--text) !important;
        letter-spacing: -0.035em;
    }
    p, li, label { color: var(--muted); }
    a { color: var(--accent) !important; text-decoration: none; }
    .topline {
        color: var(--accent);
        font-size: .82rem;
        font-weight: 700;
        letter-spacing: .18em;
        text-transform: uppercase;
        margin-bottom: .8rem;
    }
    .hero {
        padding: 3.2rem 2.7rem;
        border: 1px solid rgba(255,255,255,.10);
        border-radius: 28px;
        background: linear-gradient(120deg, rgba(23,34,58,.96), rgba(18,26,46,.88));
        box-shadow: 0 24px 80px rgba(0,0,0,.22);
        margin-bottom: 2.6rem;
    }
    .hero h1 {
        font-size: clamp(2.5rem, 6vw, 4.5rem);
        line-height: 1.05;
        margin: 0 0 .8rem 0;
    }
    .hero .role {
        color: var(--accent);
        font-size: 1.25rem;
        font-weight: 700;
        margin-bottom: 1.1rem;
    }
    .hero .intro {
        max-width: 720px;
        font-size: 1.05rem;
        line-height: 1.8;
    }
    .pill {
        display: inline-block;
        border: 1px solid rgba(115,224,193,.35);
        background: rgba(115,224,193,.08);
        color: var(--accent);
        border-radius: 999px;
        padding: .42rem .8rem;
        margin: .25rem .35rem .15rem 0;
        font-size: .84rem;
        font-weight: 600;
    }
    .section-kicker {
        color: var(--accent);
        text-transform: uppercase;
        letter-spacing: .16em;
        font-size: .76rem;
        font-weight: 700;
        margin-bottom: .35rem;
    }
    .section-title {
        font-size: 2rem;
        font-weight: 800;
        margin-bottom: 1.2rem;
    }
    .panel {
        height: 100%;
        background: rgba(18,26,46,.88);
        border: 1px solid rgba(255,255,255,.09);
        border-radius: 20px;
        padding: 1.35rem 1.45rem;
    }
    .panel h3 {
        font-size: 1.1rem;
        margin: .2rem 0 .55rem 0;
    }
    .panel p {
        line-height: 1.7;
        margin-bottom: .2rem;
    }
    .skill {
        display: inline-block;
        padding: .58rem .85rem;
        margin: .28rem;
        border-radius: 10px;
        color: #e9efff;
        background: #1b2944;
        border: 1px solid rgba(141,168,255,.22);
        font-size: .9rem;
        font-weight: 600;
    }
    .timeline {
        border-left: 2px solid rgba(115,224,193,.55);
        padding-left: 1.2rem;
        margin: .7rem 0 1.2rem .35rem;
    }
    .timeline-item {
        position: relative;
        margin-bottom: 1.25rem;
    }
    .timeline-item:before {
        content: '';
        position: absolute;
        left: -1.62rem;
        top: .35rem;
        width: .72rem;
        height: .72rem;
        border-radius: 50%;
        background: var(--accent);
        box-shadow: 0 0 0 5px rgba(115,224,193,.12);
    }
    .timeline-item strong { color: var(--text); }
    .muted-small { color: var(--muted); font-size: .88rem; }
    .contact-link {
        display: block;
        padding: .8rem 1rem;
        margin: .45rem 0;
        border-radius: 12px;
        background: #17223a;
        border: 1px solid rgba(255,255,255,.08);
    }
    .footer {
        border-top: 1px solid rgba(255,255,255,.1);
        margin-top: 3rem;
        padding-top: 1.4rem;
        color: #8491b0;
        text-align: center;
        font-size: .85rem;
    }
    div[data-testid="stButton"] button {
        border: 0;
        border-radius: 999px;
        padding: .65rem 1.2rem;
        background: var(--accent);
        color: #07131a;
        font-weight: 800;
    }
    div[data-testid="stButton"] button:hover {
        background: #9af0d8;
        color: #07131a;
    }
    @media (max-width: 700px) {
        .hero { padding: 2rem 1.4rem; }
        .block-container { padding-left: 1rem; padding-right: 1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- NAVIGATION -----------------------------
sections = ["Home", "About", "Skills", "Education", "Contact"]
nav_cols = st.columns([1.5, 1, 1, 1, 1, 1])
with nav_cols[0]:
    st.markdown("### `<CK />`", help="Chaithanya Kesulappagari")
for col, section in zip(nav_cols[1:], sections):
    with col:
        st.markdown(f"[{section}](#{section.lower()})")

st.write("")

# ----------------------------- HERO -----------------------------
st.markdown(
    """
    <div class="hero" id="home">
        <div class="topline">Welcome to my portfolio</div>
        <h1>Chaithanya<br>Kesulappagari<span style="color:#73e0c1">.</span></h1>
        <div class="role">Java Developer</div>
        <p class="intro">
            I’m an aspiring software developer with a foundation in Java,
            JDBC, web technologies and Oracle databases. I enjoy learning,
            strengthening my technical skills and contributing positively
            as part of a team.
        </p>
        <div style="margin-top:1.25rem">
            <span class="pill">Java</span>
            <span class="pill">JDBC</span>
            <span class="pill">HTML &amp; CSS</span>
            <span class="pill">Bootstrap</span>
            <span class="pill">Oracle</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- ABOUT -----------------------------
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">A little about me</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">About Me</div>', unsafe_allow_html=True)

about_col, focus_col = st.columns([1.5, 1], gap="large")
with about_col:
    st.markdown(
        """
        <div class="panel">
            <h3>Building my path in software development</h3>
            <p>
                I am a Java Developer focused on building a strong foundation
                in programming and application development. My academic
                background and technical learning have introduced me to Java,
                JDBC, Oracle, HTML, CSS and Bootstrap.
            </p>
            <p style="margin-top:.8rem">
                I value clear communication, continuous learning and adapting
                to new environments. I’m looking forward to opportunities
                where I can apply my knowledge, learn from others and grow
                as a developer.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with focus_col:
    st.markdown(
        """
        <div class="panel">
            <h3>Professional strengths</h3>
            <p>✦ Good communication and interpersonal skills</p>
            <p>✦ Focused and confident with a positive attitude</p>
            <p>✦ Self-motivated</p>
            <p style="margin-top:1rem;color:#73e0c1;font-weight:700">
                Always learning. Always improving.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")

# ----------------------------- SKILLS -----------------------------
st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">What I work with</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Technical Skills</div>', unsafe_allow_html=True)

skill_data = [
    ("Programming Language", ["Java"]),
    ("Web Technologies", ["HTML", "CSS", "Bootstrap"]),
    ("Database", ["Oracle"]),
    ("Java Technologies", ["JDBC"]),
    ("IDE", ["Eclipse"]),
]
skill_cols = st.columns(2, gap="medium")
for index, (category, skills) in enumerate(skill_data):
    with skill_cols[index % 2]:
        skill_html = "".join(f'<span class="skill">{skill}</span>' for skill in skills)
        st.markdown(
            f"""
            <div class="panel" style="margin-bottom:1rem">
                <div class="section-kicker">{category}</div>
                {skill_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------- EDUCATION -----------------------------
st.markdown('<div id="education"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">My academic journey</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Education</div>', unsafe_allow_html=True)

education_left, education_right = st.columns([1.25, 1], gap="large")
with education_left:
    st.markdown(
        """
        <div class="panel">
            <div class="timeline">
                <div class="timeline-item">
                    <strong>B.Tech — Parul University</strong><br>
                    <span class="muted-small">2023 · CGPA: 7.58</span>
                </div>
                <div class="timeline-item">
                    <strong>10+2 — NRI Junior College</strong><br>
                    <span class="muted-small">2019 · CGPA: 9.46</span>
                </div>
                <div class="timeline-item">
                    <strong>10th — SSVN School</strong><br>
                    <span class="muted-small">2017 · GPA: 8.8</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with education_right:
    st.markdown(
        """
        <div class="panel">
            <h3>Beyond the screen</h3>
            <p>🏏 Playing cricket</p>
            <p>🎵 Listening to music</p>
            <p>🎬 Watching movies</p>
            <p>🤝 Social service</p>
            <hr style="border-color:rgba(255,255,255,.1)">
            <h3>Languages</h3>
            <p>English · Telugu · Hindi</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------- EXPERIENCE / PROJECTS NOTE -----------------------------
st.markdown('<div class="section-kicker">Career journey</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Experience &amp; Projects</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="panel">
        <h3>Let’s add your professional story here</h3>
        <p>
            Your supplied resume does not currently include job history or
            project details. Add your roles, internships, project names,
            technologies and measurable outcomes here when you are ready.
            This keeps the portfolio accurate while making room to highlight
            your practical experience.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- CONTACT -----------------------------
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">Get in touch</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)

contact_left, contact_right = st.columns([1.2, 1], gap="large")
with contact_left:
    st.markdown(
        """
        <div class="panel">
            <h3>Have an opportunity or want to connect?</h3>
            <p>
                Feel free to reach out. I’m happy to connect and discuss
                software development opportunities.
            </p>
            <div class="contact-link">✉️ &nbsp;
                <a href="mailto:chaithanyakesulappagari@gmail.com">
                chaithanyakesulappagari@gmail.com</a>
            </div>
            <div class="contact-link">📞 &nbsp;
                <a href="tel:+918639364677">+91 8639364677</a>
            </div>
            <div class="contact-link">🔗 &nbsp;
                <a href="https://www.linkedin.com/in/chaithanyakesulappagari"
                   target="_blank">LinkedIn Profile</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with contact_right:
    st.markdown(
        """
        <div class="panel">
            <div class="section-kicker">Developer profile</div>
            <h3>Chaithanya Kesulappagari</h3>
            <p>Java Developer</p>
            <p class="muted-small">
                Interested in applying programming fundamentals,
                learning development tools and growing through
                practical software projects.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="footer">
        Designed and built with Python &amp; Streamlit ·
        © Chaithanya Kesulappagari
    </div>
    """,
    unsafe_allow_html=True,
)
