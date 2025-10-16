import schedule
import time
from main import run

# Schedule the pipeline to run every 1 minute
schedule.every(1).minutes.do(lambda: run(['--save_csv', '--save_sqlite', '--plot']))

print("Scheduler started. Press Ctrl+C to stop.")

try:
    while True:
        schedule.run_pending()
        time.sleep(5)
except KeyboardInterrupt:
    print("Scheduler stopped manually.")
