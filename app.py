import streamlit as st
import pandas as pd
import plotly.express as px
import os

def clean_data(df):
    df.rename(columns={'personName': 'Name', 'finalWorth': 'NetWorth', 
                       'country': 'Country', 'industries': 'Industry'}, inplace=True)
    df = df.dropna(subset=['Name', 'NetWorth', 'Country', 'Industry'])
    return df

def run_app():
    st.set_page_config(page_title="Billionaire Insights", layout="wide", page_icon="💰")

    data_file = 'billionaires.csv'
    if not os.path.exists(data_file):
        st.error(f"Data file '{data_file}' not found. Please place the CSV file in the same directory.")
        st.stop()

    df_raw = pd.read_csv(data_file)
    df = clean_data(df_raw.copy())

    st.markdown("""
<style>
    .main { background-color: #0E1117; }
    h1 { color: #FFD700; font-family: 'Helvetica Neue', sans-serif; text-align: center; }
    h2 { color: #FAFAFA; font-weight: 300; }
    p { font-size: 1.1rem; color: #B0B3B8; }
    .stMetric { background-color: #262730; padding: 15px; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

    st.title("💰 The Global Wealth Report")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Billionaires", len(df))
    col2.metric("Total Wealth Traded", f"${df['NetWorth'].sum():,.0f} B")
    col3.metric("Dominant Industry", df['Industry'].mode()[0])

    st.markdown("---")

    st.header("🏆 The Top 5 Elite")
    st.write("""
    This chart highlights the absolute pinnacle of global wealth. The top five individuals 
    control a significant portion of the world's capital, demonstrating wealth concentration.
    """)

    top_5_df = df.nlargest(5, 'NetWorth').sort_values(by='NetWorth', ascending=True)
    fig_top5 = px.bar(top_5_df, x='NetWorth', y='Name', orientation='h',
                      text='NetWorth', color='NetWorth',
                      color_continuous_scale='Sunsetdark', title="")
    fig_top5.update_layout(xaxis_title="Net Worth (Billions)", yaxis_title="", showlegend=False)
    st.plotly_chart(fig_top5, use_container_width=True)

    st.header("🌍 Wealth by Country")
    st.write("""
    This map reveals the geographic concentration of billionaires. The size and color of the markers 
    indicate the total number of billionaires residing in that country.
    """)

    country_counts = df['Country'].value_counts().reset_index()
    country_counts.columns = ['Country', 'Count']
    fig_map = px.choropleth(country_counts, locations="Country", locationmode='country names',
                            color="Count", hover_name="Country",
                            color_continuous_scale="Viridis", title="")
    st.plotly_chart(fig_map, use_container_width=True)

    st.header("🏭 Top Industries")
    st.write("""
    Which sectors create the most fortunes? This breakdown shows the industry distribution 
    among the world's richest, highlighting the most fertile grounds for massive wealth creation.
    """)

    industry_counts = df['Industry'].value_counts().head(7)
    fig_pie = px.pie(values=industry_counts.values, names=industry_counts.index,
                     hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
    fig_pie.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_pie, use_container_width=True)

if __name__ == "__main__":
    run_app()