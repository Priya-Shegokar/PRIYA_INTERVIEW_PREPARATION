import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from datetime import datetime

# ---------------------------------
# PAGE CONFIG
# ---------------------------------
st.set_page_config(page_title="Local AI Assistant", layout="centered")

st.title("🤖 Local AI Assistant (Llama3)")
st.write("Ask anything and get AI response using local model")

# ---------------------------------
# LOAD MODEL

@st.cache_resource
def load_model():
    return ChatOllama(model="llama3")  #This prevents reloading model every time

llm = load_model()

# ---------------------------------
# USER INPUT
# ---------------------------------
user_input = st.text_area("Enter your question:", height=150)

# ---------------------------------
# BUTTON
# ---------------------------------
if st.button("Generate Response"):

    if user_input.strip() == "":
        st.warning("Please enter a question!")
    else:
        with st.spinner("Generating response..."):

            # Prompt Template
            prompt = ChatPromptTemplate.from_template(
                "Answer the following question in simple and short way:\n\n{question}"
            )

            chain = prompt | llm

            # Get response
            response = chain.invoke({
                "question": user_input
            })

            output = response.content

        # ---------------------------------
        # DISPLAY OUTPUT
        # ---------------------------------
        st.subheader("✅ AI Response")
        st.markdown(f"```\n{output}\n```")

        # ---------------------------------
        # DOWNLOAD BUTTON
        # ---------------------------------
        filename = f"response_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        st.download_button(
            label="📥 Download Response",
            data=output,
            file_name=filename,
            mime="text/plain"
        )