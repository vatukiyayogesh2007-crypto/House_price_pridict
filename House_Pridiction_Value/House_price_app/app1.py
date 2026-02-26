import pandas as pd
import joblib
import streamlit as st 


model = joblib.load("model.pkl")
pipeline =  joblib.load("pipeline.pkl")

st.set_page_config(page_title= "House Pridiction Value")

st.title("House Price Pridiction ")

st.write("Enter House below details :- ")
