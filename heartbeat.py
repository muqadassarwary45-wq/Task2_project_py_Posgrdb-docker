import os
import time
import psycopg2
from psycopg2 import OperationalError
import sys
from datetime import datetime

# خواندن تنظیمات از متغیرهای محیطی (طبق بند 1.5 تا 1.7)
DB_HOST = os.getenv('DB_HOST', 'db')
DB_NAME = os.getenv('POSTGRES_DB', 'testdb')
DB_USER = os.getenv('POSTGRES_USER', 'user')
DB_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'password')
# فاصله زمانی چک کردن (پیش‌فرض ۳۰۰ ثانیه یا ۵ دقیقه)
CHECK_INTERVAL = int(os.getenv('CHECK_INTERVAL', 300))
LOG_FILE_PATH = os.getenv('LOG_FILE_PATH', None)


def log_message(message, is_error=False):
    """پیام‌ها را در کنسول و فایل لاگ می‌نویسد."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"

    # چاپ در خروجی استاندارد یا خطا (طبق بند 1.2)
    outfile = sys.stderr if is_error else sys.stdout
    print(full_message, file=outfile)

    # نوشتن در فایل اگر مسیرش داده شده باشد (طبق بند 1.7)
    if LOG_FILE_PATH:
        try:
            with open(LOG_FILE_PATH, "a") as f:
                f.write(full_message + "\n")
        except Exception as e:
            print(f"Error writing to log file: {e}", file=sys.stderr)


def check_db():
    try:
        # تلاش برای اتصال به دیتابیس
        connection = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = connection.cursor()

        # درخواست ورژن دیتابیس (طبق بند 1.1)
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()

        log_message(f"SUCCESS: Connected to {db_version[0]}")

        cursor.close()
        connection.close()

    except OperationalError as e:
        # مدیریت خطای اتصال (طبق بند 1.4 نباید برنامه بسته شود)
        log_message(f"FAILURE: Could not connect to database. Error: {e}", is_error=True)
    except Exception as e:
        log_message(f"WARNING: Unexpected error: {e}", is_error=True)


if __name__ == "__main__":
    log_message("Starting Heartbeat Service...")
    while True:
        check_db()
        # صبر کردن برای نوبت بعدی (طبق بند 1.5)
        time.sleep(CHECK_INTERVAL)