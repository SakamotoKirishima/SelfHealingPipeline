import logging
import os
from datetime import datetime
from datetime import date

import pyspark.errors
import requests
from dateutil.relativedelta import relativedelta
import random
from pyspark.sql import SparkSession
from pyspark.errors import SparkRuntimeException


# Generate a random float between 0 and, say, 3600 seconds (1 hour)
random_seconds = random.uniform(0, 3600)

# Get today's date
today = date.today()


# Get previous month
prev_month = today - relativedelta(months=1)

# Format as YYYYMM
prev_yr_mo = prev_month.strftime("%Y%m")
prev_month_date = (today.replace(day=1) - relativedelta(months=1))
prev_month_str = prev_month_date.strftime("%Y-%m-%d")

log_dir = "/home/mathsu/PycharmProjects/SelfHealingPipeline/logs"
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(log_dir, f"cm_status_pyspark_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")


# Create a named logger
logger = logging.getLogger("snapshot_pre_validation")
logger.setLevel(logging.DEBUG)

# File handler
file_handler = logging.FileHandler(log_file)
file_handler.setFormatter(logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s"))

# Console handler (optional)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s"))

# Add handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)

missing_rgns = ['MNS', 'US', "APAAR"]
# logger.info("Succeeded to initialize pyspark version: 2.4.4.502.mapr-636")
# Test messages
try:
    raise SyntaxError("""File "example.py", line 14
    ).otherwise("INVALID")   # ← Missing closing parenthesis here
    ^
SyntaxError: '(' was never closed
""")
except SyntaxError as e:
    logger.error(f"Error is: {str(e)}")
# logger.info(f"CM Status Process completed in {random_seconds} seconds")
print(f"Logs written to: {log_file}")
