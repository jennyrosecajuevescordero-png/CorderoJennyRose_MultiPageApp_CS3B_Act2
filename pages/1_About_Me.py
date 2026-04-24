import streamlit as st

st.set_page_config(page_title="About Me", page_icon="👤", layout="wide")

st.markdown("""
<style>
.hero {
    background: linear-gradient(to right, #EAE6BC, #6FB1FC);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}

.card {
    padding: 25px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.15);
}

.image-card {
    text-align: center;
    padding: 15px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.15);
    margin-top: 15px;
}

.stApp {
    background: linear-gradient(to right, #F6F4E8, #E5EEE4);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>👤 About Me</h1>
    <p>Get to know me better</p>
</div>
""", unsafe_allow_html=True)

st.write("---")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <div class="card">
    
    <h3>👋 Hello!</h3>
    <p>
    I'm <b>Jenny Rose C. Cordero</b>, an aspiring web developer and Computer Science student 
    who enjoys exploring <b>technology, coding, and web development</b>.
    I love building interactive web applications using Python, Streamlit, HTML, and JavaScript.
    </p>

    <h3>🎯 Goals</h3>
    <ul>
        <li>Improve my programming skills</li>
        <li>Build real-world projects</li>
        <li>Become a professional developer</li>
    </ul>

    <h3>💡 Interests</h3>
    <ul>
        <li>Web Development</li>
        <li>UI/UX Design</li>
        <li>Data Visualization</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

with col2:
    
    st.image("pages/WIN_20260420_14_39_34_Pro.jpg")
    
    st.markdown("""
    <div style="text-align: center; margin-left: 15px;">
        <h3 style="color: #333;">Jenny Rose C. Cordero</h3>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="image-card">
        <h4>✨ Quick Info</h4>
        <p><b>Role:</b> Student Developer</p>
        <p><b>Focus:</b> Web Apps</p>
        <p><b>Tech:</b> Python, Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

st.write("---")