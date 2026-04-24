import streamlit as st

st.set_page_config(page_title="Projects", layout="wide")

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
    transition: 0.3s;
}}

.card:hover {{
    transform: translateY(-5px);
}}

.section-title {{
    font-size: 24px;
    color: {accent};
    margin-bottom: 10px;
}}

p {{
    line-height: 1.6;
}}

.tag {{
    display: inline-block;
    padding: 5px 10px;
    margin: 3px;
    border-radius: 10px;
    background: {accent};
    color: white;
    font-size: 12px;
}}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header">
    <h1>📂 My Projects</h1>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🌐 Personal Portfolio Website</div>
    <p>
    I built this portfolio website using Streamlit to showcase my skills, projects, 
    and personal journey as a developer.
    </p>
    <p>
    It features a modern UI design, dark mode toggle, and responsive layout.
    </p>
    <span class="tag">Python</span>
    <span class="tag">Streamlit</span>
    <span class="tag">UI Design</span>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">📊 Student Management System</div>
    <p>
    I developed a simple system to manage student records including adding, 
    editing, and viewing student information.
    </p>
    <p>
    This project helped me improve my understanding of CRUD operations and data handling.
    </p>
    <span class="tag">Python</span>
    <span class="tag">Database</span>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🧮 Simple Calculator App</div>
    <p>
    A basic calculator application that performs arithmetic operations with a clean UI.
    </p>
    <p>
    This project strengthened my logic-building and UI structuring skills.
    </p>
    <span class="tag">Python</span>
    <span class="tag">Logic</span>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">💡 Future Project Idea</div>
    <p>
    I am currently planning new projects that involve web apps, automation, 
    and interactive UI systems.
    </p>
    <p>
    More updates will be added as I continue building and learning.
    </p>
    <span class="tag">In Progress</span>
</div>
""", unsafe_allow_html=True)
