import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

tips = pd.read_csv('/Users/maryjones/Elbrus/Study_files/vis/tips.csv')

# 5
st.subheader('Размер Общего Чека в зависимости от пола')
sex_filter = st.sidebar.multiselect(
    "Выберите пол (sex):",
    options=tips['sex'].unique(),
    default=tips['sex'].unique()
)

smoker_filter = st.sidebar.multiselect(
    "Является курильщиком (smoker):",
    options=tips['smoker'].unique(),
    default=tips['smoker'].unique()
)

# Фильтруем данные по выбранным опциям
filtered_tips = tips[
    (tips['sex'].isin(sex_filter)) &
    (tips['smoker'].isin(smoker_filter))
]

# Создаём FacetGrid только если есть данные после фильтрации
if not filtered_tips.empty:
    g = sns.FacetGrid(filtered_tips, col='sex', hue='smoker', height=4.5, aspect=1)
    g.map(sns.scatterplot, 'total_bill', 'tip')
    g.set_axis_labels("Total bill (US Dollars)", "Tip")
    g.add_legend()
    st.pyplot(g.fig)
else:
    st.write("Нет данных для выбранных фильтров.")