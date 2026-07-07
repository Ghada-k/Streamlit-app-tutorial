import streamlit as st

st.sidebar.success("Select Demo above.")


# Define the pages
page_0 = st.Page("Hello.py", title="Hello", icon="👋")
page_1 = st.Page("visualization.py", title="Data Visualization demo", icon="📈")
page_2 = st.Page("SessionState.py", title="Session State", icon="⌨️")
page_3 = st.Page("ShapesCalculations.py", title="Shapes Calculations", icon="🧮")

# Set up navigation
pg = st.navigation([page_0,page_1, page_2, page_3])

# Run the selected page
pg.run()