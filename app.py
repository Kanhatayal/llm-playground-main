import streamlit as st
from llm_processing import generate_response

st.set_page_config(
    page_title="AI Engineer Playground",
    layout="centered"
)

st.title("🚀 LLM Playground")
st.subheader("Experiment with LLM Parameters")

# Sidebar
st.sidebar.header("Model Configuration")

model_option = st.sidebar.selectbox(
    "Choose a Model",
    (
        "llama-3.1-8b-instant",
        "llama-3.3-70b-versatile",
        "mixtral-8x7b-32768"
    )
)

temp = st.sidebar.slider(
    "Temperature",
    0.0,
    2.0,
    0.7
)

top_p = st.sidebar.slider(
    "Top-P",
    0.0,
    1.0,
    1.0
)

user_input = st.text_area(
    "Enter your prompt",
    placeholder="Ask me anything..."
)

if st.button("Generate Response"):

    if user_input:

        with st.spinner("Thinking..."):

            try:

                response = generate_response(
                    prompt=user_input,
                    model=model_option,
                    temperature=temp,
                    top_p=top_p
                )

                st.markdown("### Response")
                st.write(response)

            except Exception as e:

                st.error(e)

    else:

        st.warning("Please enter a prompt.")