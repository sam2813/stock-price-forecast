import numpy as np
import streamlit as st
import pandas as pd
x = [1,2,3,4,5,6,7,8,9,10]

maximum_value = max(x)

minimum_value = min(x)

range = maximum_value - minimum_value

median_position = len(x)/2
median = sorted(x)[int(median_position)-1]

mean = sum(x)/len(x)

variance = np.var(x)

standard_deviation = np.std(x)


df = pd.DataFrame([["Maximum Value", maximum_value],["Minimum Value", minimum_value],
                   ["Range", range], ["Median", median], ["Mean", mean],
                   ["Variance", variance], ["Standard Deviation", standard_deviation]],
                  columns=["Item", "Value"])
st.table(df)

