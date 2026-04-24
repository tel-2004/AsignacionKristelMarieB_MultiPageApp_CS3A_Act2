import streamlit as st

st.set_page_config(page_title="Contact", layout="wide")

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

input, textarea {{
    border-radius: 10px !important;
}}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header">
    <h1>📬 Contact Me</h1>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="card">
    <div class="section-title">📧 Email</div>
    <p>juliuscarmen@example.com</p>
        
    <div class="section-title">📍 Location</div>
    <p>Philippines</p>

    <div class="section-title">💻 Availability</div>
    <p>Open for collaboration and projects</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="section-title">🌐 Let’s Connect</div>
    <p>
        I’m always open to discussing new ideas, projects, or opportunities.
    </p>
    <p>
        Feel free to send a message using the form below.
    </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="section-title">✉️ Send a Message</div>
</div>
""", unsafe_allow_html=True)

with st.form("contact_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Your Message")

    submitted = st.form_submit_button("Send Message")

    if submitted:
        if name and email and message:
            st.success("✅ Message sent successfully! I will get back to you soon.")
        else:
            st.error("⚠️ Please fill in all fields before sending.")