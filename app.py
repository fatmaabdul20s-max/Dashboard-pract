import streamlit as st
import pandas as pd
st.title("Iris Dataset Dashboard")
st.header("1. Business Understanding")
st.write("The objective of this project is to perform descriptive statistics and create a dashboard using streamlit purely based on the CRISP-DM methodology")
columns =["Sepal Length","Sepal Width","Petal Length","Petal Width","Species"]
df =pd.read_csv("iris.data",names =columns)
st.header("2.Data Understanding")
st.write("First five rows of the dataset:")
st.dataframe(df.head())
st.write("Dataset Shape:",df.shape)
st.write("Column Names:") 
st.write(df.columns.tolist())
st.header("3.Descriptive Statistics")
st.write(df.describe())
st.header("4.Missing Values")
st.write(df.isnull().sum())