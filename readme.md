# Web Scraper + Data Pipeline

## Project Goal
Automate data collection, cleaning, storage, and visualization from a target website, making it easy to analyze and monitor data over time.

## Project Setup
1. Setup GitHub repository: `web-scraper-pipeline`
2. Choose a target website (e.g., job listings, news, product prices)
3. Write a basic scraper using `Requests` and `BeautifulSoup`
4. Clean scraped data using `Pandas`
5. Store data in CSV and/or SQLite database
6. Add charts and visualizations using `Matplotlib` and `Plotly`
7. Automate script execution using cron (for macOS/Linux) or Task Scheduler (for Windows) — simulated in this project.
8. Add retries and error handling for robust scraping
9. Improve repository with CLI support and logging functionality

## Installation Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/reshmabandi1028-rgb/web-scraper-pipeline
   cd web-scraper-pipeline
2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate # macOS/Linux
   venv\Scripts\activate   # Windows
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
4. **Run the main script using with optional flags**
    ```bash
    python main.py [OPTIONS]
**Available Flags**
| Flag            | Description                                       |
|-----------------|---------------------------------------------------|
| `--save_csv`    | Save the scraped and cleaned data to CSV         |
| `--save_sqlite` | Save the cleaned data to SQLite database         |
| `--plot`        | Generate Matplotlib and Plotly charts from data  |
**Example Usage:**
```bash
python main.py --save_csv --save_sqlite --plot

### Sample Outputs
### CSV Data
- **Raw data:** [`data/raw/books_raw.csv`](data/raw/books_raw.csv) — contains the original scraped data  
  ![Raw CSV](screenshots/books_raw.png)
- **Processed/cleaned data:** [`data/processed/books.csv`](data/processed/books.csv) — cleaned and ready for analysis  
  ![Processed CSV](screenshots/books_processed.png)
### SQLite Database
- **File:** [`data/processed/books.db`](data/processed/books.db) — contains cleaned book data in a relational format
- Can be opened with DB Browser for SQLite or any SQL client
### Charts
- **Matplotlib Chart:** [`screenshots/Matplotlib_Chart.png`](screenshots/Matplotlib_Chart.png)
- **Plotly Chart:** [`screenshots/plotly_chart.png`](screenshots/plotly_chart.png)
- **Interactive Plotly Chart:** [`visuals/price_distribution.html`](visuals/price_distribution.html)

### Folder Structure
web-scraper-pipeline/
│
├── scraper/ # Scraper code
├── pipeline/ # Data cleaning & storage (CSV & SQLite)
├── visuals/ # Plotting scripts & interactive charts
├── data/
│ ├── raw/ # Raw CSV data
│ └── processed/ # Cleaned CSV and SQLite database
├── screenshots/ # Sample screenshots
├── main.py # CLI entrypoint
├── run_scheduler.py # Automation simulation
├── requirements.txt
└── README.md

### Future Improvements
- Extend the scraper to multiple websites or dynamic content using Selenium  
- Add a dashboard for real-time data visualization  
- Enhance error handling and logging with more detailed reports (beyond current basic error handling)  
- Implement automated tests for the scraper and data pipeline to ensure reliability and correctness

### License
This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).



