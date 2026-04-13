import streamlit as st
import pandas as pd
import plotly.express as px

# Config & Data Loading
st.set_page_config(page_title="Movie Data Analytics", layout="wide")

@st.cache_data 
def load_data():
    return pd.read_csv('cleaned_movie_data.csv')

df = load_data()

# Header
st.title("🍿 Movie Data Analytics Dashboard")
st.markdown("Explore what drives movie revenue and ratings using our interactive dataset. Use the filters on the left to dig into specific genres and time periods.")

# Sidebar Filters
st.sidebar.header("Filter Options")
selected_genre = st.sidebar.selectbox("Select a Primary Genre", sorted(df['primary_genre'].unique()))

min_year = int(df['release_year'].min())
max_year = int(df['release_year'].max())
selected_years = st.sidebar.slider("Select Release Year Range", min_year, max_year, (min_year, max_year))

# Apply Filters
filtered_df = df[
    (df['primary_genre'] == selected_genre) & 
    (df['release_year'] >= selected_years[0]) & 
    (df['release_year'] <= selected_years[1])
]

st.markdown(f"### Showing insights for **{selected_genre}** movies released between **{selected_years[0]}** and **{selected_years[1]}**")

# Visualizations
col1, col2 = st.columns(2)

with col1:
    st.subheader("Financial Performance: Budget vs. Revenue")
    fig1 = px.scatter(
        filtered_df, 
        x='budget', 
        y='revenue', 
        size='popularity',       
        color='vote_average',    
        hover_name='original_title', 
        labels={'budget': 'Budget ($)', 'revenue': 'Revenue ($)', 'vote_average': 'Rating out of 10'},
        color_continuous_scale='Viridis'
    )
    st.plotly_chart(fig1, use_container_width=True)
    st.caption("This interactive scatter plot shows the relationship between budget and revenue. Hover over any bubble to see the specific movie title. Bubble size represents popularity.")

with col2:
    st.subheader(f"Top 10 Highest Grossing {selected_genre} Movies")
    top_movies = filtered_df.nlargest(10, 'revenue')
    
    fig2 = px.bar(
        top_movies, 
        x='revenue', 
        y='original_title', 
        orientation='h',         
        color='vote_average',
        hover_data=['budget', 'release_year'],
        labels={'revenue': 'Revenue ($)', 'original_title': 'Movie Title', 'vote_average': 'Rating'},
        color_continuous_scale='Viridis'
    )
    fig2.update_layout(yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig2, use_container_width=True)
    st.caption("This chart highlights the most financially successful films within your selected parameters. The color gradient indicates the audience rating.")