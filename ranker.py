import pandas as pd
import numpy as np
import os

def load_data(filepath):
    """Loads the dataset and performs initial preprocessing."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    df = pd.read_csv(filepath)
    
    # Select relevant columns
    df = df[[
        "City",
        "State",
        "Google review rating",
        "Number of google review in lakhs"
    ]].copy()
    
    # Rename columns
    df = df.rename(columns={
        "Google review rating": "Rating",
        "Number of google review in lakhs": "Popularity"
    })
    
    # Clean data
    df.dropna(inplace=True)
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Popularity"] = pd.to_numeric(df["Popularity"], errors="coerce")
    df.dropna(inplace=True)
    
    return df

def add_random_distances(df, seed=42):
    """Adds a mock 'Distance_km' column to the dataframe."""
    np.random.seed(seed)
    df["Distance_km"] = np.random.randint(50, 800, size=len(df))
    return df

def rank_destinations(source_city, df, top_n=5):
    """
    Ranks weekend getaways based on distance, rating, and popularity.
    """
    data = df.copy()

    # Remove source city from recommendations
    data = data[data["City"].str.lower() != source_city.lower()]

    if data.empty:
        return pd.DataFrame()

    # Normalize values for scoring
    # Avoid division by zero
    max_rating = data["Rating"].max()
    max_pop = data["Popularity"].max()
    
    data["Rating_norm"] = data["Rating"] / max_rating if max_rating > 0 else 0
    data["Popularity_norm"] = data["Popularity"] / max_pop if max_pop > 0 else 0

    # Distance score (closer = better). Avoid division by zero.
    data["Distance_score"] = 1 / data["Distance_km"]

    # Final score calculation (Weighted Average)
    # Weights: Rating (40%), Popularity (30%), Distance (30%)
    data["Final_score"] = (
        0.4 * data["Rating_norm"] +
        0.3 * data["Popularity_norm"] +
        0.3 * data["Distance_score"]
    )

    columns_to_return = ["City", "State", "Distance_km", "Rating", "Popularity", "Final_score"]
    return data.sort_values("Final_score", ascending=False)[columns_to_return].head(top_n)

def main():
    dataset_path = "Top Indian Places to Visit.csv"
    
    try:
        print("Loading data...")
        df = load_data(dataset_path)
        df = add_random_distances(df)
        print(f"Data loaded successfully. {len(df)} locations found.")

        # Cities to generate sample output for
        test_cities = ["Kolkata", "Delhi", "Mumbai"]
        
        output_file = "sample_output.txt"
        print(f"Generating recommendations for: {', '.join(test_cities)}")
        
        with open(output_file, "w", encoding="utf-8") as f:
            for city in test_cities:
                header = f"\nTop Weekend Getaways from {city}\n" + "="*40 + "\n"
                print(header.strip())
                f.write(header)
                
                if city in df["City"].values:
                    recommendations = rank_destinations(city, df)
                    f.write(recommendations.to_string(index=False))
                    print(recommendations.to_string(index=False))
                else:
                    msg = f"City '{city}' not found in dataset.\n"
                    f.write(msg)
                    print(msg)
                
                f.write("\n\n")
        
        print(f"\nSample output saved to '{output_file}'")

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
