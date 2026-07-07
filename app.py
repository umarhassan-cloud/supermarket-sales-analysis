import streamlit as st
import nbformat
from nbconvert import HTMLExporter

# Page configuration
st.set_page_config(page_title="Supermarket Sales Portfolio", layout="wide", page_icon="📊")

# Top Tabs create karein
tab1, tab2 = st.tabs(["📊 Interactive Dashboard", "🐍 Python Jupyter Code"])

# --- TAB 1: POWER BI DASHBOARD ---
with tab1:
    st.title("🛒 Supermarket Sales Interactive Dashboard")
    st.markdown("Yeh interactive dashboard Supermarket Sales ka exploratory data analysis display karta hai jise Power BI par banaya gaya hai.")
    
    # Yahan apna wahi Power BI ka public link paste karein jo aap ne copy kiya tha
    powerbi_url = "https://app.powerbi.com/view?r=eyJrIjoiYTE3N2MxYmItYmYwMS00ZmI4LTlkN2MtNjUzZmVkYjY1NjZlIiwidCI6IjEyYjIyMWIzLTA0NjQtNDIyMy04OWU1LTg4ODgzNTc3OGI1OCIsImMiOjl9" 
    
    st.markdown(
        f'<iframe title="Supermarket Sales Analysis" width="100%" height="650" '
        f'src="{powerbi_url}" frameborder="0" allowFullScreen="true"></iframe>',
        unsafe_allow_html=True
    )

# --- TAB 2: JUPYTER NOTEBOOK CODE ---
with tab2:
    st.title("👨‍💻 Exploratory Data Analysis (EDA) Code")
    st.markdown("Aap ki Jupyter Notebook ka live code, data cleaning aur backend analysis niche maujood hai:")
    
    try:
        # Aap ke folder mein notebook ka naam 'edaprojectsql.ipynb' hai
        notebook_path = "edaprojectsql.ipynb" 
        
        with open(notebook_path, "r", encoding="utf-8") as f:
            notebook_content = nbformat.read(f, as_version=4)
            
        # Notebook ko HTML layout mein convert karne ke liye
        html_exporter = HTMLExporter()
        (body, resources) = html_exporter.from_notebook_node(notebook_content)
        
        # HTML output ko Streamlit component mein render karna
        st.components.v1.html(body, height=800, scrolling=True)
    except Exception as e:
        st.error(f"Notebook load karne mein error aaya: {e}")