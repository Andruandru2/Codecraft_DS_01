import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("E://foordeliver//aids//Project//DS tasks//TK-1.csv", skiprows=4)
print(df.head())

year=input("Enter the year between 1960 to 2024 for histogram: ")

if year not in df.columns:
    print("Try a year between 1960 to 2024")
else:
    df[year]= pd.to_numeric(df[year], errors='coerce')
    pop_data= df[year].dropna()

    plt.figure(figsize=(10,5))
    plt.hist(pop_data, bins=30)
    plt.title(f"Population Distribution Across Countries ({year})")
    plt.xlabel("Population")
    plt.ylabel("No of countries")
    plt.show()

# Bar Chart

country_name = input("\nEnter the Country name for the bar chart: ")   # <-- change this to any country (example: "Aruba", "Afghanistan")

# Filter country data
country_data = df[df["Country Name"].str.lower() == country_name.lower()]

if country_data.empty:
    print("Country not found, check the spelling")
else:
    start_year = input("Enter the start year for 1960: ")
    end_year = input("Enter the end year to 2024: ")

    start_year = int(start_year) if start_year else 1960
    end_year = int(end_year) if end_year else 2024


# Select only years (1960–2024)
    years = [str(year) for year in range(start_year, end_year+1)]

    # Extract population values
    population = country_data[years].values.flatten()

    # Convert to numeric (handle missing values)
    population = pd.to_numeric(population, errors="coerce")

    # Plot bar chart
    plt.figure(figsize=(14,5))
    plt.bar(years, population)
    plt.title(f"Population Trend of {country_name} ({start_year}–{end_year}))")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()