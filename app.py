import pandas as pd
import matplotlib as mtb
import streamlit as st
import plotly.express as px
from streamlit_option_menu import option_menu


#df=pd.read_csv("IAoJuM.csv")
st.set_page_config(layout="wide")
st.title("Cofee shop")
#loading data
df=pd.read_csv("IAoJuM.csv")


select=option_menu(
    menu_title=None,
    options=["Customer ID","Customer Name","Country","City","State","Postal Code","Region","Region","Product ID","Category","Sub-Category","Product Name","Sales","Quantity"],
    orientation="horizontal"
)



