import re

def clean_data(df):
    """Clean scraped data safely"""
    if df.empty:
        return df
    
    # Remove any non-numeric character except dot
    df['price'] = df['price'].apply(lambda x: float(re.sub(r'[^0-9.]', '', x)))
    df.drop_duplicates(inplace=True)
    return df

# Optional: standalone test
if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv("data/raw/books_raw.csv")
    df = clean_data(df)
    print(df.head())
