import streamlit as st
import pandas as pd
from pathlib import Path

# Load the Video Game Sales dataset from data folder.
data_folder = Path(__file__).resolve().parent / "data"
df = pd.read_csv(data_folder / "vgsales.csv")

# Create sidebar navigation for the app.
st.sidebar.title("Navigation")
page = st.sidebar.radio("Choose a page:", ["Home", "Console Wars"])
                                            #"Global Gaming Tastes", "隐藏游戏发现"

# Open the planned regional comparison without changing the existing navigation.
if st.sidebar.checkbox("Explore Global Gaming Tastes"):
    page = "Global Gaming Tastes"

if page == "Home":
    # Welcome section for the Home page.
    st.title("🎮 Video Game Sales Explorer")
    st.write("Welcome! This interactive app explores video game sales across different platforms, genres, publishers, and regions.")


    # Show a quick overview of the dataset.
    st.subheader("Dataset at a glance")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(label="Game Records", value=f"{len(df)}")
    col2.metric(label="Platforms", value=df["Platform"].nunique())
    col3.metric(label="Genres", value=df["Genre"].nunique())
    col4.metric(label="Publishers", value=df["Publisher"].nunique())

    st.caption("The dataset contains video game releases and their sales in North America, Europe, Japan, other regions, and worldwide.")
    st.markdown("***")
    st.image(str(data_folder / "dawit-Fwr4wTBX9RU-unsplash.jpg"))
    st.markdown("***")

    # Interactive dataset section.
    st.subheader("Explore the Dataset")
    st.write("Select a platform to view its video game sales records.")

    # Let the user view every platform or select one platform.
    platforms = ["All Platforms"] + df["Platform"].unique().tolist()
    selected_platform = st.selectbox("Select a platform:", platforms)

    # Filter the DataFrame according to the user's selection.
    if selected_platform == "All Platforms":
        filtered_df = df
    else:
        filtered_df = df[df["Platform"] == selected_platform]

    # Create an interactive DataFrame.
    st.subheader("Filtered Results")
    st.write(f"Number of games found: {len(filtered_df)}")
    st.dataframe(filtered_df)

elif page == "Console Wars":
    st.title("🎮 Console Wars")
    st.write("Compare video game platforms by sales region and year.")

    # Give names for each sales region in the dataset.
    regions = {
        "Global": "Global_Sales",
        "North America": "NA_Sales",
        "Europe": "EU_Sales",
        "Japan": "JP_Sales",
        "Other Regions": "Other_Sales",
    }

    # Let the user choose a sales region.
    selected_region = st.selectbox("Select a sales region:", regions.keys())

    sales_column = regions[selected_region]

    # Let the user select one year to compare.
    selected_year = st.slider("Select a year:", min_value=1980, max_value=2020)

    # Keep only games released during the selected year.
    console_data = df[df["Year"] == selected_year]

    # Find the ten platforms with the highest sales.
    platform_sales = console_data.groupby("Platform")[sales_column].sum()
    platform_sales = platform_sales[platform_sales > 0]
    platform_sales = platform_sales.sort_values(ascending=False)
    platform_sales = platform_sales.head(10)

    if len(platform_sales) > 0:
        winning_platform = platform_sales.index[0]
        winning_sales = platform_sales.iloc[0]

        st.subheader("🏆 Console War Winner")
        st.success(f"{winning_platform} wins in {selected_region} at {selected_year}!")

        winner_column, sales_column_display = st.columns(2)
        winner_column.metric(label="Winning Platform", value=winning_platform)
        sales_column_display.metric(label="Total Sales", value=f"{winning_sales:.2f} million")

        st.subheader(f"Top 10 Platforms in {selected_region}")
        st.bar_chart(platform_sales)

        st.subheader("Platform Sales Ranking")
        st.dataframe(platform_sales)
    else:
        st.write("No sales data is available for this region and year.")

elif page == "Global Gaming Tastes":
    st.title("🌍 Global Gaming Tastes")
    st.write("Compare game genres across regions for a release-year range.")

    # Choose a range from the years actually recorded in the dataset.
    available_years = df["Year"].dropna()
    year_range = st.slider(
        "Release year range:",
        min_value=int(available_years.min()),
        max_value=int(available_years.max()),
        value=(int(available_years.min()), int(available_years.max())),
    )
    selected_genres = st.multiselect(
        "Game genres:",
        options=sorted(df["Genre"].dropna().unique().tolist()),
        default=sorted(df["Genre"].dropna().unique().tolist()),
    )

    # Apply both filters to the same records for every regional comparison.
    taste_data = df[
        df["Year"].between(year_range[0], year_range[1])
        & df["Genre"].isin(selected_genres)
    ]
    st.caption(
        "Sales are in millions of units for games released in the selected years."
    )
    st.metric("Matching game records", f"{len(taste_data):,}")

    if taste_data.empty:
        st.info("No matching records. Select a genre or widen the year range.")
    else:
        # Keep Global out of the regional comparison to avoid double counting.
        taste_regions = {
            "NA_Sales": "North America",
            "EU_Sales": "Europe",
            "JP_Sales": "Japan",
            "Other_Sales": "Other Regions",
        }
        genre_sales = (
            taste_data.groupby("Genre")[list(taste_regions)].sum()
            .rename(columns=taste_regions)
        )
        genre_order = genre_sales.sum(axis=1).sort_values(ascending=False).index
        genre_sales = genre_sales.loc[genre_order]

        st.subheader("Regional sales side by side")
        region_columns = st.columns(len(taste_regions))
        for column, region_name in zip(region_columns, taste_regions.values()):
            column.metric(region_name, f"{genre_sales[region_name].sum():.2f} million")

        st.subheader("Genre sales by region")
        st.bar_chart(genre_sales, stack=False)
        st.caption("Each group shows the same genre across the four regions.")
        st.dataframe(genre_sales)

        st.subheader("Genre share within each region (%)")
        region_totals = genre_sales.sum().replace(0, float("nan"))
        genre_share = genre_sales.div(region_totals, axis="columns").mul(100)
        st.dataframe(genre_share.round(1))
        st.caption(
            "Shares use only the selected genres and release years. "
            "A blank column means that region has no recorded sales for this selection."
        )

        st.subheader("Matching game records")
        st.dataframe(taste_data)

#elif page == "Global Gaming Tastes":
    #st.title("Global Gaming Tastes")

# elif page == "隐藏游戏发现":
    #st.title("隐藏游戏发现")
