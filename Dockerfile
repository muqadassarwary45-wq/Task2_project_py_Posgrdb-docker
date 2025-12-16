# استفاده از پایتون نسخه سبک
FROM python:3.9-slim

# تنظیم دایرکتوری کاری داخل کانتینر
WORKDIR /app

# کپی کردن فایل نیازمندی‌ها و نصب آن‌ها
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# کپی کردن کد برنامه به داخل کانتینر
COPY . .

# اجرای برنامه پایتون
CMD ["python", "heartbeat.py"]