import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_huggingface import HuggingFaceEndpoint
from langchain_huggingface import ChatHuggingFace
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage,AIMessage
from langchain_core.prompts import ChatPromptTemplate

import os 

## page config
st.set_page_config(page_title="Simple ChatBot Using Langchain",page_icon="🚀")

#Title
st.title("Smart ChatBot For You")
st.markdown("Learn Generative Ai Basics with HuggingFace ultra-fast model!")

with st.sidebar:
    st.header("Settings")

    #API Key
    api_key= st.text_input("Your API",type="password",help="Get API on Huggingface Website" )
    if api_key:
        st.success("API key received")
    else:
        st.warning("Enter ApI Key")
    
    #Model selection
    model_name = st.selectbox(
            "Model",
            ["meta-llama/Llama-3.1-8B-Instruct", "Qwen/Qwen2.5-7B-Instruct"],
            index=0 )

    #clear button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# Intialize chat history

if "messages" not in st.session_state:
    st.session_state.messages = []


## Initialize LLM
@st.cache_resource
def get_chain(api_key,model_name):
    if not api_key:
        return None
    
    ## Initialize the Huggingface Model
    llm=HuggingFaceEndpoint(
            repo_id=model_name,
            huggingfacehub_api_token=api_key,
            temperature= 0.7,
            max_new_tokens=500,
            streaming=True, )

    chat_model =ChatHuggingFace(llm=llm)
    
                         
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "you are a Smart Assistant powered by HuggingFace. Answer questions clrealy and concisely,Remeber previous conversation."),
        ("placeholder","{chat_history}"),
        ("user","{question}")
    ])

    ## Create Chain
    chain = prompt| chat_model | StrOutputParser()

    return chain
chain= get_chain(api_key,model_name)

if not chain:
    st.markdown("Please Enter your API Key to start Chatting")

else:
    ##displat the chat messages

    for message in st.session_state.messages:
        if isinstance(message, HumanMessage):
            role = "user"
        else:
            role = "assistant"
        with st.chat_message(role):
            st.write(message.content)

    ## chat input
    if question:= st.chat_input("Ask me anything..."):
        ## Add user message to session state
        st.session_state.messages.append(HumanMessage(content=question))
        with st.chat_message("user"):
            st.write(question)

        # Generate Response
        with st.chat_message("Assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try:
                #stream response fro HF
                for chunk in chain.stream({
                    "question":question,
                    "chat_history":st.session_state.messages}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + "|")
                message_placeholder.markdown(full_response)

                # Add to history
                st.session_state.messages.append(AIMessage(content=full_response))
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("_ _ _")
st.markdown("@@@ 💡 Try These Examples:")
col1,col2 = st.columns(2)
with col1:
    st.markdown("- What is Langchain")
    st.markdown("- Explain GenAi")
with col2:
    st.markdown("- How do I learn GenAi ")
    st.markdown("- Tell me about DecodeLabs")

# Footer
st.markdown("_ _ _")
st.markdown("Built With Langchain and HuggingFace | Enjoy the Speed! ⚡️")

    