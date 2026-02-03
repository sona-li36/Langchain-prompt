from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate,load_prompt
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
model = ChatOpenAI()

st.header('Research Tool')

paper_input =st.selectbox("Select Reserch Paper Name",["Select...", "Attention Is All You Need","Bert: Training of Deep Learning Bidirectional Transformer","GPT-3:Language Models are Few -Short Learner","Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox("Select Explanation Style",["Beginner-Friendly","Technical","Code-oriented","Mathematically"])

length_input = st.selectbox("Select Explanation lenghth",["Short(1-2 paragraphs)","Medium(3-5 paragraphs)","Long(detailed explanataion)"]) 

template = load_prompt('template.json')

if st.button('Summarize'):
    chain = template | model 
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'lenghth_input':length_input
        
    })

st.write(result.content)