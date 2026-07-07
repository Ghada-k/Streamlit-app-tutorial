import streamlit as st

st.header("Shapes Calculations")

st.sidebar.title("Configuration")

with st.sidebar:
    shape = st.selectbox("Choose shape:", ["Circle" , "Rectangle"])

if shape == "Circle":
    radius = st.number_input("Radius:", min_value = 0.0 , step = 0.01)
    area = radius * radius * 3.14
    perimeter = 2*3.14*radius

if shape == "Rectangle":
    height = st.number_input("Height:", min_value = 0.0)
    width = st.number_input("Width:", min_value = 0.0)
    area = height * width
    perimeter = 2*(height + width)

compute_btn = st.button("Compute Area and Perimeter")
if compute_btn:
    st.write("Area:", area)
    st.write("Perimeter:", perimeter)
