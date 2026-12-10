# import csv
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_FILE = Path("data.csv")
SCRIPT_FILE = Path(__file__)

def load_data(csv_file: Path, script_file: Path | None = None) -> tuple[bool, pd.DataFrame | None]:
  data = None
  try:
    data = pd.read_csv(csv_file)
    success = True
  except FileNotFoundError:
    print(f"{csv_file.name} not found.")
    if isinstance(script_file, Path):
      print(f"Please ensure the file is present in the same directory as {script_file.name}.")
    else:
      print(f"Please ensure the file is present in the same directory as this script.")
    success = False
  except Exception as e:
    print(f"Error loading {csv_file.name}: {e}")
    success = False
  return success, data

def display_data(data: pd.DataFrame) -> None:
  print("Album Data:")
  print(f"rows: {len(data):,}; columns: {data.shape[1]}")
  print(data.to_string())

def get_avg_sales_for_artist(data: pd.DataFrame, artist_name: str, country_code: str) -> np.float64:
  country_code = country_code.strip().lower()
  artist_name = artist_name.strip()
  artist_rows = data[data["AlbumArtist"] == artist_name]
  # print(artist_rows.to_string())
  if country_code == "uk":
    mean = artist_rows["UKCertSales"].mean()
  elif country_code == "us":
    mean = artist_rows["USCertSales"].mean()
  # print(mean)
  return mean

def get_total_sales_for_artist(data: pd.DataFrame, artist_name: str, country_code: str):
  country_code = country_code.strip().lower()
  artist_name = artist_name.strip()
  artist_rows = data[data["AlbumArtist"] == artist_name]
  # print(artist_rows.to_string())
  if country_code == "uk":
    sum_ = artist_rows["UKCertSales"].sum()
  elif country_code == "us":
    sum_ = artist_rows["USCertSales"].sum()
  # print(mean)
  return sum_

def get_avg_sales_for_country(data: pd.DataFrame, country_code: str) -> np.float64:
  country_code = country_code.strip().lower()
  if country_code == "uk":
    mean = data["UKCertSales"].mean()
  elif country_code == "us":
    mean = data["USCertSales"].mean()
  return mean

def get_total_sales_for_country(data: pd.DataFrame, country_code: str):
  country_code = country_code.strip().lower()
  if country_code == "uk":
    sum_ = data["UKCertSales"].sum()
  elif country_code == "us":
    sum_ = data["USCertSales"].sum()
  return sum_

def get_number_of_albums_for_artist(data: pd.DataFrame, artist_name: str):
    artist_name = artist_name.strip()
    # Filter the DataFrame for rows matching the specified artist and get the row count
    count = int((data['AlbumArtist'] == artist_name).sum())
    return count

def analyze_data(data: pd.DataFrame) -> dict:
  country_codes = ["UK", "US"]
  unique_artists = data['AlbumArtist'].unique().tolist()
  # avg_sales_for_artist
  avg_sales_for_artist = {}
  for artist in unique_artists:
    avg_sales_for_artist[artist] = {}
  for artist in unique_artists:
    for country_code in country_codes:
      avg_sales = get_avg_sales_for_artist(data, artist, country_code)
      avg_sales_for_artist[artist][country_code] = avg_sales
  # avg_sales_for_country
  avg_sales_for_country = {}
  for country_code in country_codes:
    avg_sales_for_country[country_code] = get_avg_sales_for_country(data, country_code)
  # print(avg_sales_for_country)
  # total_sales_for_artist
  total_sales_for_artist = {}
  for artist in unique_artists:
    total_sales_for_artist[artist] = {}
  for artist in unique_artists:
    for country_code in country_codes:
      total_sales = get_total_sales_for_artist(data, artist, country_code)
      total_sales_for_artist[artist][country_code] = total_sales
  # total_sales_for_country
  total_sales_for_country = {}
  for country_code in country_codes:
    total_sales_for_country[country_code] = get_total_sales_for_country(data, country_code)
  # number_of_albums_for_artist
  number_of_albums_for_artist = {}
  for artist in unique_artists:
    number_of_albums_for_artist[artist]= get_number_of_albums_for_artist(data, artist)
  return {
      "unique_artists": unique_artists,
      "avg_sales_for_artist": avg_sales_for_artist,
      "avg_sales_for_country": avg_sales_for_country,
      "total_sales_for_artist": total_sales_for_artist,
      "total_sales_for_country": total_sales_for_country,
      "number_of_albums_for_artist": number_of_albums_for_artist
  }

"""
Example dict for avg_sales_for_artist:
{
  "ArtistName": { "UK": 10,
            "US": 10 },
}
"""

def display_results(analysis: dict) -> None:
  print("Unique Artists:")
  for artist in analysis["unique_artists"]:
    print(f"* {artist}")
  print()
  print("Average Sales by Artist and Country:")
  for artist, sales_by_country in analysis["avg_sales_for_artist"].items():
    for country_code, avg_sales in sales_by_country.items():
      print(f"{artist}: average sales in {country_code}: {avg_sales}")
  print()
  print("Average Sales by Country for all Artists:")
  for country_code, avg_sales in analysis["avg_sales_for_country"].items():
    print(f"{country_code}: average sales: {avg_sales}")
  print()
  print("Total Sales by Artist and Country:")
  for artist, sales_by_country in analysis["total_sales_for_artist"].items():
    for country_code, total_sales in sales_by_country.items():
      print(f"{artist}: total sales in {country_code}: {total_sales}")
  print()
  print("Total Sales by Country for all Artists:")
  for country_code, total_sales in analysis["total_sales_for_country"].items():
    print(f"{country_code}: total sales: {total_sales}")
  print()
  print("Number of albums by each Artist present in the data set:")
  for artist, number_of_albums in analysis["number_of_albums_for_artist"].items():
    print(f"{artist}: {number_of_albums}")

def calculate_percentages(data: pd.DataFrame) -> pd.DataFrame:
  data_copy = data.copy()

  # Calculate total combined sales for each album
  total_combined_sales = data_copy['UKCertSales'] + data_copy['USCertSales']

  # Calculate percentages
  data_copy['UKSalesPct'] = (data_copy['UKCertSales'] / total_combined_sales) * 100
  data_copy['USSalesPct'] = (data_copy['USCertSales'] / total_combined_sales) * 100

  return data_copy

def display_percentages(data: pd.DataFrame) -> None:
  # Display the selected columns to show results
  # display_cols = ['AlbumArtist', 'AlbumName', 'UKCertSales', 'USCertSales', 'UKSalesPct', 'USSalesPct']
  display_cols = ['AlbumArtist', 'AlbumName', 'UKSalesPct', 'USSalesPct']
  # display(data[display_cols])
  print(data[display_cols].to_string())

def display_low_and_high(data: pd.DataFrame) -> None:
  data['TotalSales'] = data['UKCertSales'] + data['USCertSales']

  # Find the index of the lowest and highest selling albums
  lowest_idx = data['TotalSales'].idxmin()
  highest_idx = data['TotalSales'].idxmax()

  # Extract the album information
  lowest_selling = data.loc[lowest_idx]
  highest_selling = data.loc[highest_idx]

  print("Lowest Selling Album:")
  print(f"\tArtist: {lowest_selling['AlbumArtist']}")
  print(f"\tAlbum:  {lowest_selling['AlbumName']}")
  print(f"\tTotal Sales: {lowest_selling['TotalSales']:,} (UK: {lowest_selling['UKCertSales']:,}, US: {lowest_selling['USCertSales']:,})")
  print()
  print("Highest Selling Album:")
  print(f"\tArtist: {highest_selling['AlbumArtist']}")
  print(f"\tAlbum:  {highest_selling['AlbumName']}")
  print(f"\tTotal Sales: {highest_selling['TotalSales']:,} (UK: {highest_selling['UKCertSales']:,}, US: {highest_selling['USCertSales']:,})")

def create_visualization(data: pd.DataFrame):
  # copy the dataset
  df = data.copy()

  # Convert ReleaseDate to datetime objects and calculate combined total sales
  df['ReleaseDate'] = pd.to_datetime(df['ReleaseDate'])
  df['TotalSales'] = df['UKCertSales'] + df['USCertSales']

  # Sort chronologically for proper trend lines
  df = df.sort_values('ReleaseDate')

  # Configure Seaborn style
  sns.set_theme(style="whitegrid")

  # Set figure size
  plt.figure(figsize=(12, 6))

  # Create a line plot tracking sales trend over time per artist
  sns.lineplot(
      data=df,
      x='ReleaseDate',
      y='TotalSales',
      hue='AlbumArtist',
      marker='o',
      linewidth=2.5,
      markersize=8
  )

  # Add meaningful titles and labels
  plt.title("Certified Album Sales Trends Over Time", fontsize=14, pad=15)
  plt.xlabel("Release Year", fontsize=12)
  plt.ylabel("Total Certified Sales (in Millions)", fontsize=12)

  # Format Y-axis ticks to represent Millions
  ax = plt.gca()
  ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, p: f'{y*1e-6:.1f}M'))

  # Save the plot as visualization.png
  plt.savefig('visualization.png', bbox_inches='tight', dpi=300)
  plt.show()

def main():
  print("=== Data Analysis and Visualization ===")
  print()
  print("== Certified Album Sales ==")

  # options
  # sns.set_theme(style="whitegrid", palette="colorblind")
  # pd.set_option("display.max_columns", 20)

  # load data file
  success, data = load_data(DATA_FILE, SCRIPT_FILE)
  # print(success)
  # print(type(data))
  if success == False:
    return
  print("Data loaded succesfully.")
  print()
  print("= Data =")
  print()
  display_data(data)

  # country_codes = ["US", "UK"]

  analysis = analyze_data(data)
  # print(analysis)
  print()
  print("= Analysis =")
  print()
  display_results(analysis)
  print()
  print("The percentage of certified sales in UK and US for each album:")
  data_with_percentages = calculate_percentages(data)
  display_percentages(data_with_percentages)
  print()
  display_low_and_high(data)
  create_visualization(data)

main()
