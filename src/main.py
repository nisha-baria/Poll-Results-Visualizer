import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
import os

# --- ERROR HANDLING FOR WORDCLOUD ---
try:
    from wordcloud import WordCloud
    WORDCLOUD_AVAILABLE = True
except ImportError:
    WORDCLOUD_AVAILABLE = False

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Poll Results Visualizer", layout="wide")

# --- IMPROVED CUSTOM CSS (Fixes Header & Metric Visibility) ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #f8f9fa;
    }

    /* Target the Main Title and Subheaders to ensure they are visible */
    h1, h2, h3, p {
        color: #111111 !important;
    }
    
    /* Metrics Styling - Force Dark Text */
    div[data-testid="stMetric"] {
        background-color: #ffffff !important;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border: 1px solid #eef0f2;
    }

    /* Target the actual numbers/values in boxes */
    div[data-testid="stMetricValue"] > div {
        color: #111111 !important;
        font-weight: 800 !important;
        font-size: 2rem !important;
    }
    
    /* Target the labels in boxes */
    div[data-testid="stMetricLabel"] > label {
        color: #222222 !important;
        font-weight: 600 !important;
        font-size: 18px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- DATA LOADING ---
@st.cache_data
def load_data():
    # પ્રોજેક્ટના મુખ્ય ફોલ્ડરનો પાથ શોધો
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # ડેટા ફાઇલનો સાચો પાથ સેટ કરો (src ની બહાર data ફોલ્ડરમાં)
    file_path = os.path.join(current_dir, '..', 'data', 'poll_data.csv')
    
    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    else:
        # જો ફાઈલ ના મળે તો સેમ્પલ ડેટા બનાવો
        data = {
            'Respondent_ID': range(1, 101),
            'Age_Group': np.random.choice(['18-24', '25-34', '35-44', '45+'], 100),
            'Preferred_Tech': np.random.choice(['Python', 'Java', 'JavaScript', 'C++', 'Rust'], 100),
            'Satisfaction_Score': np.random.randint(1, 6, 100),
            'Feedback': ['Excellent', 'Good', 'Average', 'Needs work'] * 25
        }
        return pd.DataFrame(data)

df = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.header("🔍 Filters")
age_filter = st.sidebar.multiselect("Select Age Group:", options=df["Age_Group"].unique(), default=df["Age_Group"].unique())
tech_filter = st.sidebar.multiselect("Select Technology:", options=df["Preferred_Tech"].unique(), default=df["Preferred_Tech"].unique())

# Filter data logic
filtered_df = df[(df["Age_Group"].isin(age_filter)) & (df["Preferred_Tech"].isin(tech_filter))]

# --- HEADER ---
st.title("📊 Poll Results Visualizer")
st.write("Understand your survey data through comprehensive graphs.")

# --- KEY METRICS (The 4 Boxes) ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Responses", len(filtered_df))
with col2:
    avg_sat = round(filtered_df["Satisfaction_Score"].mean(), 2) if not filtered_df.empty else 0
    st.metric("Avg Satisfaction", f"{avg_sat}/5")
with col3:
    top_tech = filtered_df['Preferred_Tech'].mode()[0] if not filtered_df.empty else "N/A"
    st.metric("Top Technology", top_tech)
with col4:
    status = "Active" if len(filtered_df) > 0 else "No Data"
    st.metric("Poll Status", status)

st.divider()

# --- VISUALIZATIONS ---
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("🚀 Technology Popularity")
    if not filtered_df.empty:
        tech_counts = filtered_df['Preferred_Tech'].value_counts().reset_index()
        tech_counts.columns = ['Technology', 'Count']
        
        fig_bar = px.bar(tech_counts, 
                         x='Technology', 
                         y='Count', 
                         color='Technology', 
                         template="plotly_white",
                         text_auto=True)
        st.plotly_chart(fig_bar, use_container_width=True)

with row1_col2:
    st.subheader("🎂 Age Distribution")
    if not filtered_df.empty:
        fig_pie = px.pie(filtered_df, names='Age_Group', hole=0.4)
        st.plotly_chart(fig_pie, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("📈 Satisfaction Scores")
    if not filtered_df.empty:
        fig_hist = px.histogram(filtered_df, x="Satisfaction_Score", nbins=5, color_discrete_sequence=['#636EFA'])
        st.plotly_chart(fig_hist, use_container_width=True)

with row2_col2:
    st.subheader("☁️ Word Cloud")
    if not filtered_df.empty and WORDCLOUD_AVAILABLE:
        text = " ".join(review for review in filtered_df.Feedback)
        wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
        fig_wc, ax = plt.subplots()
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis("off")
        st.pyplot(fig_wc)
    elif not WORDCLOUD_AVAILABLE:
        st.warning("Wordcloud missing. Run: pip install wordcloud")
    else:
        st.write("No data available.")

# --- DATA TABLE ---
st.divider()
st.subheader("📋 Raw Data Explorer")
st.dataframe(filtered_df, use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.info("Developed for Data Science Portfolio")