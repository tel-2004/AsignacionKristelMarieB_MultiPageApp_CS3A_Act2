import streamlit as st

st.set_page_config(page_title="My Portfolio", layout="wide")

theme = st.sidebar.toggle("🌙 Dark Mode")

if theme:
    bg = "#ADEBB3"
    card = "#161b22"
    text = "#e6edf3"
    accent = "#090a0a"
else:
    bg = "#ADEBB3"
    card = "#f8f8f8"
    text = "#1f2937"
    accent = "#353573"

st.markdown(f"""
<style>

.stApp {{
    background: {bg};
    color: {text};
    font-family: 'Segoe UI', sans-serif;
}}

.hero {{
    text-align: center;
    padding: 60px 20px;
}}

.hero h1 {{
    font-size: 48px;
    color: {accent};
    margin-bottom: 10px;
}}

.hero p {{
    font-size: 18px;
    opacity: 0.8;
}}

.card {{
    background: {card};
    padding: 30px;
    border-radius: 20px;
    box-shadow: 8px 8px 20px rgba(0,0,0,0.15),
                -8px -8px 20px rgba(255,255,255,0.05);
    margin-bottom: 25px;
    transition: 0.3s;
}}

.card:hover {{
    transform: translateY(-5px);
}}

.section-title {{
    font-size: 26px;
    margin-bottom: 10px;
    color: {accent};
}}

p {{
    line-height: 1.6;
}}

img {{
    border-radius: 15px;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.3);
}}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🌐 My Portfolio</h1>
    <p>💻 Developer | 🎨 UI Designer | 🚀 Future Innovator</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([2,1])

with col1:
    st.markdown(f"""
<div class="card">
    <div class="section-title">👋 Hi! I'm Kristel Marie B. Asignacion</div>
    
<p>
        Welcome to my personal portfolio website. This space showcases my journey, 
        projects, and passion for technology and design.
</p>

<p>
        I am a Computer Science student focused on building modern, 
        user-friendly applications and exploring creative solutions through code.
</p>

<p>
        Here, you'll find the projects I've worked on, the skills I'm developing, 
        and my continuous growth as an aspiring developer.
</p>

<p>
        I believe in learning by building and turning ideas into real-world systems.
</p>
</div>
""", unsafe_allow_html=True)

with col2:
    st.image("pages/9158bd9d-862e-45b2-bb83-f30507cedb35.jpg", width=350)
    st.markdown("""
    <div class="card">
        <div class="">Student Developer</div>
        </div>
    """, unsafe_allow_html=True)
