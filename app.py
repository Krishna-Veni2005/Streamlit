import streamlit as st
import pandas as pd
import numpy as np

st.title('hello streamlit')

st.write('Ths is  a simple text')

df=pd.DataFrame({
    'firstcolumn':[1,2,3,4],
    'seconcolumn':[10,20,30,40]
})

st.write("The Data Frame is")
st.write(df)


chat_data=pd.DataFrame(
    np.random.rand(20,3),columns=['a','b','c']
)
chat_data1=pd.DataFrame(
    [[1,2,3],[4,5,6],[7,8,9],[3,6,8]],columns=['a','b','c']
)

st.line_chart(chat_data1)