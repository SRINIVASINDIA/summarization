import streamlit as st
import simple_lib as glib

st.set_page_config(page_title="Document Summarization")
st.title("Document Summarization")

# Three input options
option = st.radio(
    "Choose input method:",
    ["Upload File", "Paste Text", "Article URL"]
)

content = None
input_text = st.text_area("How would you like the document summarized?")

if option == "Upload File":
    uploaded_file = st.file_uploader("Upload a document", type=["pdf", "docx"])
    if uploaded_file:
        content = uploaded_file
        
elif option == "Paste Text":
    content = st.text_area("Paste your text here:", height=200)
    
elif option == "Article URL":
    content = st.text_input("Enter article URL:")

summarize_button = st.button("Summarize", type="primary")

if summarize_button and content and input_text:
    st.subheader("Summary")
    with st.spinner("Running..."):
        response_content = glib.get_summary(content, input_text, option)
        st.write(response_content)
elif summarize_button:
    st.warning("Please provide both content and summarization instructions.")
