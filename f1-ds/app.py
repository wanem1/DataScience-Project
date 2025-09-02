import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')


print("hello worlds")
#setting config page

st.set_page_config (
    page_title = "F1 Data Science Learning Hub",
    page_icon = "🏁",
    layout = "wide"
    )

#Title and Introduction 

st.title(" Formula 1 Data Science")
st.markdown("""Welcome to your F1 data science learning experience! We'll explore data, create visualizations, 
and build machine learning models step by step **with detailed code explanations**.
""")

#sidebar for navigation

st.sidebar.title("Learning Modules")
module = st.sidebar.selectbox(
    " Chhose a Module:",
     ["Data Loading & Exploration", "Data Cleaning",
     "Visualizations", "Statistical Analysis",
    "Machine Learning", "Code Deep Dive",
   "Insights & Conclusions"])

#load data

@st.cache_data

def load_data(): #this function loads our data and caches it for better performance.
    try:
        df = pd.read_csv("F:\DataScience_Project\f1-ds\f1-ds\data\AllRace.csv")
        return df
    except FileNotFoundError:
        st.error("Please make sure 'allrace.csv' is in the 'data' folder")
        return None
df = load_data() #loading data

st.write("hello world")