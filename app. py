
import streamlit as st

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Assistant")
st.write("Your personal learning companion.")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a feature",
    ["Home", "My Notes", "Study Helper"]
)

if page == "Home":
    st.header("Welcome!")
    st.write("Learn smarter, not harder.")
    st.info("Your study journey starts here.")

elif page == "My Notes":
    st.header("📝 My Notes")
    subject = st.text_input("Subject name")
    notes = st.text_area("Write your study notes")

    if st.button("Save Notes"):
        if subject and notes:
            st.success("Notes saved for this session!")
        else:
            st.warning("Enter subject and notes first.")

elif page == "Study Helper":
    st.header("🧠 Study Helper")
    question = st.text_input("What do you want to learn?")
    if st.button("Submit Question"):
        if question:
            st.write("Your question:", question)
            st.info("AI answering feature will be added in the next stage.")

