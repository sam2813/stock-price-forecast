from datetime import datetime

import streamlit as st

from service.TickerService import TickerService

ticker_list = TickerService()

ticker_firm = st.selectbox("Choose a ticker", ticker_list.symbols)

start_date = st.slider(
    "Please slide for a start date",
    min_value=datetime(2010, 1, 1, 00, 00),
    max_value=datetime(2023, 1, 1, 00, 00),
    value=datetime(2015, 1, 1, 00, 00),
    format="MM/DD/YY - hh:mm")
st.write("Selected start date:", start_date)

end_date = st.slider(
    "Please slide for an end date",
    min_value=start_date,
    max_value=datetime(2023, 1, 1, 00, 00),
    value=datetime(2015, 1, 1, 00, 00),
    format="MM/DD/YY - hh:mm")
st.write("Selected end date:", end_date)

filters = {
    "start": start_date,
    "end": end_date,
}

st.table(ticker_list.ticker_history(ticker_firm, filters))
