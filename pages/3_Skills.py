import streamlit as st

# 🎨 Custom Background Color
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #F6F4E8, #E5EEE4);
}
    </style>
    """,
    unsafe_allow_html=True
)

st.title("💡 Skills")

st.subheader("💻 Programming")

python = st.slider("Python", 0, 100, 80)
js = st.slider("JavaScript", 0, 100, 70)
php = st.slider("PHP", 0, 100, 75)

st.progress(python)
st.write("Python")

st.progress(js)
st.write("JavaScript")

st.progress(php)
st.write("PHP")

st.subheader("🎨 Design")
design = st.slider("UI Design", 0, 100, 85)
st.progress(design)

st.subheader("🛠 Tools")
st.write("✔ GitHub")
st.write("✔ VS Code")
st.write("✔ Streamlit")