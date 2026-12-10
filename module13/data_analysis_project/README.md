# Project Title
## Data Analysis and Visualization - Certified Album Sales
# Description
I analyzed certified album sales data for legendary British rock bands—specifically
The Beatles and The Rolling Stones—across their key historical discographies from the late 1960s to early 1970s.
The dataset includes release dates, certified unit sales in the UK, certified unit sales in the US,
and US certification statuses (Gold/Platinum).

This dataset was selected because of the massive historical cultural footprint of "The British Invasion."
It provides clean, numeric comparison metrics (US vs. UK certified sales markets) that make it an ideal candidate for
demonstrating data cleaning, custom mathematical aggregates, percentage distributions,
and chronological time-series visualizations.

The program loads the data from `data.csv`, runs multiple statistical and percentage calculations,
and produces a visualization tracking sales trends over time.
# Dataset
Here is a description of the columns inside `data.csv`:
- **`AlbumArtist`**: The name of the recording artist or group (e.g., The Beatles, The Rolling Stones).
- **`AlbumName`**: The title of the released studio or compilation album.
- **`ReleaseDate`**: The original release date of the album formatted as `YYYY-MM-DD`.
- **`UKCertSales`**: The certified unit sales achieved in the United Kingdom.
- **`USCertSales`**: The certified unit sales achieved in the United States.
- **`USCertStatus`**: The official certification award level given in the US market (e.g., Gold, Platinum).
- **`USCertStatusMultiplier`**: The multiplier associated with the US (RIAA) certification
  (e.g., `11` represents an album certified 11x Platinum).
# Analysis
The analysis program performs several distinct statistical computations on the album dataset:
1. **Aggregations by Artist and Country**:
   - Computes both the *total sales* and the *average sales* of certified units,
     segmented individually for each artist and each market (US and UK).
2. **Overall Country Market Performance**:
   - Evaluates the total and mean certified sales across all artists to compare overall
     US market reception versus the UK market.
3. **Album Percentage Contribution**:
   - Calculates the percentage contribution of UK sales vs. US sales for each individual
     record based on the combined total regional sales.
4. **Extremum Detection (Highs and Lows)**:
   - Programmatically identifies the overall highest-selling and lowest-selling albums
     in the dataset using pandas index minimum and maximum indicators (`.idxmin()` and `.idxmax()`).
5. **Album Volume Count**:
   - Counts the absolute number of discography entries representing each artist in the dataset.
# Visualization
The program generates and saves a time-series plot to `visualization.png`:
- **What the Chart Shows**: The chart plots the total combined certified sales (US and UK combined)
  on the Y-axis against the release date on the X-axis.
  Each artist is designated with a distinct color, tracking chronological sales performance for individual albums.
- **Why this Chart was Selected**: A line chart with data markers is ideal for historical release timelines.
  It reveals performance progression over time, showing peaks
  (like *Sgt. Pepper's Lonely Hearts Club Band* in 1967) and valleys,
  and makes comparing the relative sales scale of the two concurrent rock bands intuitive.
# How to Run the Program
Open the notebook in Colab (or other IPython notebook compatible software) and run all cells,
top to bottom.

Or, ensure all `.py` files are in the same directory and run `main.py` like this:

`python main.py`

Ensure that `data.csv` is present in the same directory.
# Python Concepts Used
1. **File Input/Output & Exception Handling**
   - The project uses `pathlib.Path` to locate and load local CSV files safely.
   - Robust `try-except` blocks are used to catch errors such as `FileNotFoundError`
     and unexpected parsing issues.

2. **Data Wrangling & Analysis with Pandas**
   - The project utilizes Pandas DataFrames to perform structural operations,
     filtering, grouping, sorting, and index-based minimum/maximum lookups
     (`.idxmin()` / `.idxmax()`).
   - Vectorized math calculations are applied directly across Series columns
     (e.g., calculating sales percentage splits).

3. **Custom Function Design & Modular Programming**
   - The application is organized into specialized helper functions
     (e.g., `load_data`, `analyze_data`, `calculate_percentages`, `create_visualization`)
     to maintain a clean, reusable structure.
   - Modern type annotations are implemented on function signatures
     (e.g., `data: pd.DataFrame -> tuple[bool, pd.DataFrame | None]`)
     to improve code readability and provide robust documentation.

4. **Data Visualization with Seaborn and Matplotlib**
   - The application configures figure styling with Seaborn (`sns.set_theme`)
     and builds publication-quality visual trends using line plotting (`sns.lineplot`).
   - Matplotlib formatting helper functions (`plt.FuncFormatter`) are implemented
     to convert large raw sales values into easy-to-read tick labels (e.g., in Millions).
