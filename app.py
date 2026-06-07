import streamlit as st
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

st.title("📝 AI Text Summarizer")
st.write("Convert long text into a short and meaningful summary.")

text = st.text_area(
    "Enter your text",
    height=250,
    placeholder="Paste your paragraph or article here..."
)

if st.button("✨ Summarize"):

    if text.strip():

        parser = PlaintextParser.from_string(
            text,
            Tokenizer("english")
        )

        summarizer = LsaSummarizer()

        summary = summarizer(parser.document, 3)

        summary_text = " ".join(
            [str(sentence) for sentence in summary]
        )

        st.success("Summary Generated!")

        st.subheader("📄 Summary")
        st.write(summary_text)

    else:
        st.warning("Please enter some text.")