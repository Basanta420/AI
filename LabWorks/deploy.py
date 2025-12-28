import streamlit as st 
import joblib
st.title('Iris Flower Classifier ')
model=joblib.load('model.joblib')
sp_length=st.number_input('Enter Sepel Length')
sp_width=st.number_input('Enter SepalWidthCm')
petal_length=st.number_input('Enter Petel Length')
petal_width=st.number_input('Enter Petal Width')


if(st.button("predict")):
    pred=model.predict([[sp_length,sp_width,petal_length,petal_width]])[0]
    st.success(f"Predicted Species is {pred}")

