import os
import glob
import pandas as pd

#Step 1: Load the JSON file

def load_json() -> pd.DataFrame:
    """
    Find the most-recent trends_*.json file in data/ and load it
    into a Pandas DataFrame.
    """
    # Use glob to find any trends_YYYYMMDD.json file
    files = sorted(glob.glob("data/trends_*.json"))

    if not files:
        raise FileNotFoundError(
            "No trends_*.json file found in data/. Run task1 first."
        )

    #Pick the most recent file
    json_path = files[-1]

    df = pd.read_json(json_path)
    print(f"Loaded {len(df)} stories from {json_path}")
    return df


#Step 2: Clean the DataFrame

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply a series of cleaning steps and print the row count
    after each one.
    """

    #2a: Remove duplicate post_ids 
    before = len(df)
    df = df.drop_duplicates(subset=["post_id"])
    print(f"\nAfter removing duplicates: {len(df)}  (removed {before - len(df)})")

    #2b: Drop rows with missing critical fields
    before = len(df)
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls:      {len(df)}  (removed {before - len(df)})")

    #2c: Ensure correct data types
    # score and num_comments must be integers (JSON may load them as float)
    df["score"]        = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    #2d: Remove low-quality stories (score < 5)
    before = len(df)
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}  (removed {before - len(df)})")

    #2e: Strip leading/trailing whitespace from titles
    df["title"] = df["title"].str.strip()

    return df


#Step 3: Save as CSV

def save_csv(df: pd.DataFrame) -> None:
    """
    Save the cleaned DataFrame to data/trends_clean.csv and
    print a per-category summary.
    """
    os.makedirs("data", exist_ok=True)   # ensure data/ exists
    output_path = "data/trends_clean.csv"

    df.to_csv(output_path, index=False, encoding="utf-8")
    print(f"\nSaved {len(df)} rows to {output_path}")

    # Print how many stories per category
    print("\nStories per category:")
    counts = df["category"].value_counts()
    for cat, count in counts.items():
        print(f"  {cat:<15} {count}")




def main():
    # 1. Load
    df = load_json()

    # 2. Clean
    df = clean_data(df)

    # 3. Save
    save_csv(df)


if __name__ == "__main__":
    main()
