import streamlit as st

st.set_page_config(page_title="About Me", layout="wide")

theme = st.sidebar.toggle("🌙 Dark Mode")

if theme:
    bg = "#ADEBB3"
    card = "#161b22"
    text = "#e6edf3"
    accent = "#58a6ff"
else:
    bg = "#ADEBB3"
    card = "#f0f3f7"
    text = "#1f2937"
    accent = "#2563eb"

st.markdown(f"""
<style>

.stApp {{
    background: {bg};
    color: {text};
    font-family: 'Segoe UI', sans-serif;
}}

.header {{
    text-align: center;
    padding: 50px 20px;
}}

.header h1 {{
    color: {accent};
    font-size: 42px;
}}

.card {{
    background: {card};
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 20px;
    box-shadow: 6px 6px 15px rgba(0,0,0,0.2);
}}

.section-title {{
    font-size: 24px;
    color: {accent};
    margin-bottom: 10px;
}}

p {{
    line-height: 1.6;
}}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header">
    <h1>👤 About Me</h1>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([2,1])

with col1:
    st.markdown(f"""
<div class="card">
    <div class="section-title"></div>
    <p>
    Hello! I'm <b>Kristel Marie B. Asignacion</b>, a Computer Science student who is passionate 
    about building modern, functional, and visually appealing digital solutions.
    </p>
    <p>
    I enjoy transforming ideas into real applications and continuously improving 
    my skills through hands-on projects and experimentation.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">💻 My Journey</div>
    <p>
    My journey in technology started with curiosity about how systems and websites work. 
    Over time, I developed a strong interest in programming, design, and problem-solving.
    </p>
    <p>
    I focus on learning by building projects that challenge my creativity and technical skills.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🎓 Education</div>
    <p>
    I am currently pursuing a <b>Bachelor of Science in Computer Science</b>, 
    where I am gaining knowledge in software development, system design, and algorithms.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🚀 What I’m Working On</div>
    <p>
    I am currently focused on improving my development skills by building web applications 
    and exploring modern design techniques.
    </p>
    <p>
    I aim to create projects that are not only functional but also provide a great user experience.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🎯 Goals</div>
    <p>
    My goal is to become a full-stack developer and work on innovative projects 
    that solve real-world problems.
    </p>
    <p>
    I strive to continuously learn, grow, and adapt to new technologies in the field.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🎨 Personal Interests</div>
    <p>
    Outside of coding, I enjoy exploring design ideas, improving user interfaces, 
    and learning about new tech trends.
    </p>
    <p>
    I believe creativity and logic go hand in hand when building great digital products.
    </p>
</div>
""", unsafe_allow_html=True)
with col2:
    st.image("pages/9158bd9d-862e-45b2-bb83-f30507cedb35.jpg", width=250)
