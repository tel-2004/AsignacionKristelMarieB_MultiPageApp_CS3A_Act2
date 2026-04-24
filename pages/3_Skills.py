import streamlit as st

st.set_page_config(page_title="Skills", layout="wide")

theme = st.sidebar.toggle("🌙 Dark Mode")

if theme:
    bg = "#ADEBB3"
    card = "#161b22"
    text = "#e6edf3"
    accent = "#58a6ff"
    bar_bg = "#30363d"
else:
    bg = "#ADEBB3"
    card = "#f0f3f7"
    text = "#1f2937"
    accent = "#2563eb"
    bar_bg = "#d1d5db"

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
    margin-bottom: 15px;
}}

.skill {{
    margin-bottom: 15px;
}}

.bar {{
    background: {bar_bg};
    border-radius: 10px;
    height: 10px;
    overflow: hidden;
}}

.bar-fill {{
    height: 10px;
    background: {accent};
    border-radius: 10px;
}}

p {{
    margin: 5px 0;
    line-height: 1.5;
}}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header">
    <h1>🛠️ My Skills</h1>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
<div class="section-title">💻 Technical Skills</div>

<div class="skill">
        <p>Python</p>
    <div class="bar"><div class="bar-fill" style="width: 85%"></div></div>
</div>

<div class="skill">
        <p>Streamlit</p>
    <div class="bar"><div class="bar-fill" style="width: 80%"></div></div>
</div>

<div class="skill">
        <p>HTML / CSS</p>
    <div class="bar"><div class="bar-fill" style="width: 75%"></div></div>
</div>

<div class="skill">
        <p>UI/UX Design</p>
    <div class="bar"><div class="bar-fill" style="width: 70%"></div></div>
</div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🧠 What I Can Do</div>
<p>
    I can build simple to intermediate web applications using Python and Streamlit.
</p>
<p>
    I focus on creating clean UI layouts, responsive designs, and functional systems.
</p>
<p>
    I also enjoy solving logic problems and improving my coding efficiency.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">🚀 Currently Improving</div>
    <p>
    • Advanced Python programming  
    • Full-stack web development  
    • Better UI/UX design principles  
    • API integration  
    </p>
</div>
""", unsafe_allow_html=True)
