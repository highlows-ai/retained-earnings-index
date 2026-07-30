from pathlib import Path
from rei.data import load_retained_earnings_csv
from rei.index import build_retained_earnings_index


def main() -> None:
    data_path = Path("data/raw/retained_earnings_sample.csv")
    if not data_path.exists():
        print(f"Missing data file: {data_path}")
        return

    df = load_retained_earnings_csv(str(data_path))
    index_df = build_retained_earnings_index(df)
    print(index_df.tail())


if __name__ == "__main__":
    main()
