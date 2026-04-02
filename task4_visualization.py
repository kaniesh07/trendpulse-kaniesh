import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches   # for custom legend patches

# ---------- Step 1: Setup ----------

def load_data() -> pd.DataFrame:
    """Load the analysed CSV from Task 3."""
    df = pd.read_csv("data/trends_analysed.csv")
    print(f"Loaded {len(df)} rows from data/trends_analysed.csv")
    return df


def ensure_outputs_folder() -> None:
    """Create the outputs/ directory if it does not exist."""
    os.makedirs("outputs", exist_ok=True)


#Chart 1: Top 10 stories by score

def chart1_top_stories(df: pd.DataFrame, ax=None, save: bool = True) -> None:
    """
    Horizontal bar chart of the top 10 stories ranked by score.
    Titles longer than 50 characters are truncated with '…'.
    """
     

    top10 = df.nlargest(10, "score").sort_values("score")

    
    titles = top10["title"].apply(
        lambda t: t[:50] + "…" if len(t) > 50 else t
    )
    scores = top10["score"]

    standalone = ax is None   # are we drawing into a subplot or standalone?
    if standalone:
        fig, ax = plt.subplots(figsize=(10, 6))

    # Draw horizontal bars
    bars = ax.barh(titles, scores, color="steelblue")

    # Label each bar with its score value
    for bar, score in zip(bars, scores):
        ax.text(
            bar.get_width() + max(scores) * 0.01,   # just right of bar end
            bar.get_y() + bar.get_height() / 2,
            f"{score:,}",
            va="center", fontsize=8
        )

    ax.set_title("Top 10 Stories by Score", fontsize=13, fontweight="bold")
    ax.set_xlabel("Score (upvotes)")
    ax.set_ylabel("Story Title")
    ax.tick_params(axis="y", labelsize=8)

    if standalone:
        plt.tight_layout()
        plt.savefig("outputs/chart1_top_stories.png", dpi=150, bbox_inches="tight")
        print("Saved outputs/chart1_top_stories.png")
        plt.close()


#Chart 2: Stories per category

def chart2_categories(df: pd.DataFrame, ax=None, save: bool = True) -> None:
    """
    Bar chart showing the number of stories in each category.
    Each bar gets a distinct colour.
    """
    counts     = df["category"].value_counts()
    categories = counts.index.tolist()
    values     = counts.values.tolist()

    # One colour per bar
    colours = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2"]

    standalone = ax is None
    if standalone:
        fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(categories, values, color=colours[: len(categories)])

    # Annotate bar tops with counts
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.2,
            str(val),
            ha="center", fontsize=9
        )

    ax.set_title("Stories per Category", fontsize=13, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Number of Stories")
    ax.set_ylim(0, max(values) + 3)

    if standalone:
        plt.tight_layout()
        plt.savefig("outputs/chart2_categories.png", dpi=150, bbox_inches="tight")
        print("Saved outputs/chart2_categories.png")
        plt.close()


# Chart 3: Score vs Comments (scatter)

def chart3_scatter(df: pd.DataFrame, ax=None, save: bool = True) -> None:
    """
    Scatter plot: x = score, y = num_comments.
    Popular stories (is_popular == True) are coloured orange;
    non-popular ones are coloured blue.
    """
    popular     = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    standalone = ax is None
    if standalone:
        fig, ax = plt.subplots(figsize=(8, 6))

    #Plot two groups with different colours
    ax.scatter(
        not_popular["score"], not_popular["num_comments"],
        color="steelblue", alpha=0.6, label="Not Popular", s=40
    )
    ax.scatter(
        popular["score"], popular["num_comments"],
        color="darkorange", alpha=0.8, label="Popular", s=60, marker="D"
    )

    ax.set_title("Score vs Comments", fontsize=13, fontweight="bold")
    ax.set_xlabel("Score (upvotes)")
    ax.set_ylabel("Number of Comments")
    ax.legend(title="is_popular", fontsize=9)

    if standalone:
        plt.tight_layout()
        plt.savefig("outputs/chart3_scatter.png", dpi=150, bbox_inches="tight")
        print("Saved outputs/chart3_scatter.png")
        plt.close()


#Bonus: Combined Dashboard 

def dashboard(df: pd.DataFrame) -> None:
    """
    Combine all 3 charts into a single 1×3 figure and save as
    outputs/dashboard.png.
    """
    fig, axes = plt.subplots(1, 3, figsize=(22, 7))

    # Draw each chart into its subplot (save=False so we don't save separately)
    chart1_top_stories(df, ax=axes[0])
    chart2_categories (df, ax=axes[1])
    chart3_scatter    (df, ax=axes[2])

    # dashboard title
    fig.suptitle("TrendPulse Dashboard", fontsize=18, fontweight="bold", y=1.01)

    plt.tight_layout()
    plt.savefig("outputs/dashboard.png", dpi=150, bbox_inches="tight")
    print("Saved outputs/dashboard.png")
    plt.close()


# ---------- Main ----------

def main():
    # 1. Setup
    df = load_data()
    ensure_outputs_folder()

    # 2. Individual charts (each saves its own PNG)
    chart1_top_stories(df)
    chart2_categories(df)
    chart3_scatter(df)

    # 3. Bonus: dashboard
    dashboard(df)

    print("\nAll charts saved to outputs/")


if __name__ == "__main__":
    main()
