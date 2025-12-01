import streamlit as st
import pandas as pd
import numpy as np

st.title("This is streamlit text input")
name=st.text_input('Enter your name:')

if name:
    st.write(f"Hello {name}")
    

age=st.slider("Select you age",0,100,25)
st.write(age)



chat_data=pd.DataFrame(
    np.random.rand(20,3),columns=['a','b','c']
)
chat_data1=pd.DataFrame(
    [[1,2,3],[4,5,6],[7,8,9],[3,6,8]],columns=['a','b','c']
)

st.line_chart(chat_data1)

st.write('Select options')
options=["Python","java","C++","JavaScript"]
choice=st.selectbox("select the things in the options",options)
st.write(f"Selected option from the list is:  {choice}")

df=pd.DataFrame({
    'names':["krishna","kavya","Murali"],
    "ages":[23,34,56]
})
df.to_csv("sampledata.csv")
st.write(df)




uploaded_file=st.file_uploader("choose a cvs file",type="csv")
if uploaded_file is not None:
    df=pd.read_csv(uploaded_file)
    st.write(df)