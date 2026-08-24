from ingestion.gs_ingestion import load_gs_companyfacts, extract_retained_earnings

def ingest_gs():
    facts = load_gs_companyfacts()
    re_data = extract_retained_earnings(facts)

    print("\n--- Goldman Sachs Retained Earnings Ingestion ---")

    if not re_data:
        print("GS: No structured retained earnings found — fallback required.")
    else:
        print("GS: Structured retained earnings tags found:")
        for tag, series in re_data.items():
            print(f"  {tag}: {len(series)} points")


def main():
    if not data_path.exists():
        print(f"Missing data file: {data_path}")
        return

    df = load_retained_earnings_csv(str(data_path))
    index_df = build_retained_earnings_index(df)
    print(index_df.tail())

    print("Retained Earnings Index Engine Loaded")
    ingest_gs()


if __name__ == "__main__":
    main()
