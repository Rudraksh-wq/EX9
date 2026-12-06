"""Basic exploratory analysis for the Experiment 9 student dataset."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "student-performance.csv"
OUTPUT_FILE = ROOT / "performance_comparison.png"


def load_data() -> pd.DataFrame:
    """Load the documented CSV dataset."""
    return pd.read_csv(DATA_FILE)


def analyze(df: pd.DataFrame) -> None:
    """Print core checks and summary statistics."""
    print("Rows:", len(df))
    print("Duplicate rows:", int(df.duplicated().sum()))
    print("Missing values:", int(df.isna().sum().sum()))
    print("\nDescriptive statistics:")
    print(df[["assignment_marks", "midterm_marks", "final_marks", "total_marks"]].describe().round(2))
    top_student = df.loc[df["total_marks"].idxmax()]
    print(f"\nHighest performer: {top_student.student_name} ({top_student.total_marks}/100)")


def create_chart(df: pd.DataFrame) -> None:
    """Create and save a chart of average assessment marks."""
    averages = df[["assignment_marks", "midterm_marks", "final_marks"]].mean()
    ax = averages.plot(kind="bar", color=["#2563eb", "#16a34a", "#f97316"], title="Average Student Performance")
    ax.set_xlabel("Assessment")
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 50)
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE, dpi=160)
    print(f"\nChart saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    data = load_data()
    analyze(data)
    create_chart(data)
