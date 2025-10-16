import os
import matplotlib.pyplot as plt
import plotly.express as px

def plot_prices_matplotlib(df, save_path="visuals/price_distribution.png"):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    df['price'].hist(bins=10)
    plt.title("Price Distribution")
    plt.xlabel("Price")
    plt.ylabel("Count")
    plt.savefig(save_path)
    plt.show()
    print(f"Saved plot at {save_path}")

def plot_prices_plotly(df, save_path="visuals/price_distribution.html"):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    fig = px.histogram(df, x='price', title="Book Prices")
    fig.write_html(save_path)
    print(f"Saved interactive plot at {save_path}")
