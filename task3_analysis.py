import pandas as pd
import numpy as np

#Step 1: Load & explore 

def load_and_explore() -> pd.DataFrame:
    """
    Load trends_clean.csv and print basic exploration info.
    """
    df = pd.read_csv("data/trends_clean.csv")

    print(f"Loaded data: {df.shape}")   # (rows, cols)

    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))

    # Overall averages (Pandas)
    avg_score    = df["score"].mean()
    avg_comments = df["num_comments"].mean()
    print(f"\nAverage score   : {avg_score:,.0f}")
    print(f"Average comments: {avg_comments:,.0f}")

    return df


#Step 2: NumPy statistics

def numpy_stats(df: pd.DataFrame) -> None:
    """
    Use NumPy to compute and print descriptive stats for `score`,
    find the most-commented story, and identify the biggest category.
    """
    scores = df["score"].to_numpy()        # convert column to NumPy array

    print("\n--- NumPy Stats ---")
    print(f"Mean score   : {np.mean(scores):,.0f}")
    print(f"Median score : {np.median(scores):,.0f}")
    print(f"Std deviation: {np.std(scores):,.0f}")
    print(f"Max score    : {np.max(scores):,}")
    print(f"Min score    : {np.min(scores):,}")

    
    top_cat   = df["category"].value_counts().idxmax()
    top_count = df["category"].value_counts().max()
    print(f"\nMost stories in: {top_cat} ({top_count} stories)")

    
    most_commented = df.loc[df["num_comments"].idxmax()]
    print(f'\nMost commented story: "{most_commented["title"]}"'
          f'  — {most_commented["num_comments"]:,} comments')


#Step 3: Add new columns

def add_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add two derived columns:
      engagement  = num_comments / (score + 1)
      is_popular  = True if score > mean score, else False
    """
    
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    
    avg_score = df["score"].mean()
    df["is_popular"] = df["score"] > avg_score

    return df




def save_result(df: pd.DataFrame) -> None:
    """
    Save the enriched DataFrame to data/trends_analysed.csv.
    """
    output_path = "data/trends_analysed.csv"
    df.to_csv(output_path, index=False, encoding="utf-8")
    print(f"\nSaved to {output_path}")


def main():
    
    df = load_and_explore()

    
    numpy_stats(df)

    
    df = add_columns(df)

    
    save_result(df)


if __name__ == "__main__":
    main()
