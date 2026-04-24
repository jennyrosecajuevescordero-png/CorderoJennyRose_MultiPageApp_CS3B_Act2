import streamlit as st

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #F6F4E8, #E5EEE4);
}
    }

    input {
        background-color: #e6ffe6 !important;
        color: #000000 !important;
        border-radius: 8px;
        padding: 8px;
    }

    textarea {
        background-color: #e6ffe6 !important;
        color: #000000 !important;
        border-radius: 8px;
        padding: 8px;
    }
    
    label {
        color: #333333 !important;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("📞 Contact Me")

name = st.text_input("👤 Name")
email = st.text_input("📧 Email")
message = st.text_area("💬 Message")

if st.button("Send Message"):
    if name and email and message:
        st.success(f"Thanks {name}! Your message has been sent ✅")
    else:
        st.error("Please complete all fields.")

st.markdown("---")

st.subheader("🌐 Social Links")
st.write("🔗 GitHub: https://github.com/yourusername")
st.write("🔗 Facebook: https://facebook.com/yourprofile")