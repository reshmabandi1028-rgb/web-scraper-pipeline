import click
from scraper.scraper import scrape_books
from pipeline.cleaning import clean_data
from pipeline.storage import save_csv as save_csv_file, save_sqlite as save_sqlite_file
from visuals.plot import plot_prices_matplotlib, plot_prices_plotly
from loguru import logger
import time

# Logging setup
logger.add("logs/scraper.log", rotation="500 MB", level="INFO")


def fetch_with_retries(scrape_func, retries=3, backoff=2):
    """
    Call a scraping function with retries and exponential backoff.
    """
    for attempt in range(1, retries + 1):
        try:
            logger.info(f"Scraping attempt {attempt}")
            df = scrape_func()
            logger.info("Scraping successful")
            return df
        except Exception as e:
            logger.error(f"Scraping attempt {attempt} failed: {e}")
            if attempt < retries:
                sleep_time = backoff ** attempt
                logger.info(f"Retrying in {sleep_time} seconds...")
                time.sleep(sleep_time)
            else:
                logger.error("All retry attempts failed.")
                return None


@click.command()
@click.option('--save_csv', is_flag=True, help="Save CSV")
@click.option('--save_sqlite', is_flag=True, help="Save SQLite DB")
@click.option('--plot', is_flag=True, help="Generate plots")
def run(save_csv, save_sqlite, plot):
    logger.info("Scraper run started")

    try:
        # Step 1: Scrape books with retries
        df = fetch_with_retries(scrape_books)
        if df is None or df.empty:
            logger.error("Scraping failed or returned no data. Exiting pipeline.")
            return

        # Step 2: Clean data
        try:
            df = clean_data(df)
            logger.info("Data cleaning successful")
        except Exception as e:
            logger.error(f"Data cleaning failed: {e}")
            return

        # Step 3: Save CSV
        if save_csv:
            try:
                save_csv_file(df, "data/processed/books.csv")
                logger.info("CSV saved successfully")
            except Exception as e:
                logger.error(f"Saving CSV failed: {e}")

        # Step 4: Save SQLite
        if save_sqlite:
            try:
                save_sqlite_file(df, "data/processed/books.db")
                logger.info("SQLite DB saved successfully")
            except Exception as e:
                logger.error(f"Saving SQLite DB failed: {e}")

        # Step 5: Generate plots
        if plot:
            try:
                plot_prices_matplotlib(df)
                plot_prices_plotly(df)
                logger.info("Plots generated successfully")
            except Exception as e:
                logger.error(f"Plotting failed: {e}")

    except Exception as e:
        logger.error(f"Unexpected error in pipeline: {e}")

    logger.info("Scraper run finished")
    print("Pipeline completed successfully!")


if __name__ == "__main__":
    run()
