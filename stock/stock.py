import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf
import warnings

warnings.filterwarnings('ignore')

#st.image("/Users/maryjones/Downloads/YahooFinance.png")
st.title('Данные о котировках компании Apple')
st.write('Отображает финансовые данные компании за выбранный период')

st.markdown('''
        **Apple Inc. (AAPL)**
        
        **NASDAQ: AAPL · Real-Time Price** · USD''')
st.divider()

st.sidebar.subheader("Выберете отчетный период:")

start = st.sidebar.date_input('Начало', value="today", min_value='2021-01-01', max_value='today')

end = st.sidebar.date_input('Окончание', value="today", min_value='2021-01-01', max_value='today')

st.sidebar.divider()
st.sidebar.write('Дополнительные метрики:')
max_check = st.sidebar.checkbox('Max цена за день', value=False)
min_check = st.sidebar.checkbox('Min цена за день', value=False)

tickerSymbol = 'AAPL'
tickerData = yf.Ticker(tickerSymbol)


if start < end:
    tickerDf = tickerData.history(start=start, end=end)

    st.subheader('График цены закрытия продаж')
    close_stats = st.line_chart(tickerDf.Close)

    st.subheader('Объемы торгов')
    volume_stats = st.line_chart(tickerDf.Volume)
    
    if min_check:
        st.subheader('Минимальная цена за день')
        st.line_chart(tickerDf.Low)
        
    if max_check:
        st.subheader('Максимальная цена за день')
        st.line_chart(tickerDf.High)
    
elif start == end:
    pass
else:
    raise Exception('Начало периода должно предшествовать его окончанию.')


    

