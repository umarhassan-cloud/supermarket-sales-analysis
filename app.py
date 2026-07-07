import streamlit as st

# Page configuration
st.set_page_config(page_title="Supermarket Sales Dashboard", layout="wide", page_icon="📊")

st.title("🛒 Supermarket Sales Interactive Dashboard")
st.markdown("This interactive dashboard displays the exploratory data analysis of supermarket sales built using Power BI.")

# Yahan apna copy kiya hua Power BI link paste karein
powerbi_url = "https://app.powerbi.com/view?r=eyJrIjoiYTE3N2MxYmItYmYwMS00ZmI4LTlkN2MtNjUzZmVkYjY1NjZlIiwidCI6IjEyYjIyMWIzLTA0NjQtNDIyMy04OWU1LTg4ODgzNTc3OGI1OCIsImMiOjl9"

# Power BI dashboard ko Streamlit mein embed karne ke liye iframe components
st.markdown(
    f'<iframe title="Supermarket Sales Analysis" width="100%" height="600" '
    f'src="{powerbi_url}" frameborder="0" allowFullScreen="true"></iframe>',
    unsafe_allow_html=True
)