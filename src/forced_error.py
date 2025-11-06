import logging
from _datetime import datetime
import os

log_dir = "/home/mathsu/PycharmProjects/SelfHealingPipeline/logs"
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(log_dir, f"cm_status_pyspark_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
print(log_file)

# Create a named logger
logger = logging.getLogger("sample_error")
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
try:
    sol = 6/0
except ZeroDivisionError as e:
    logger.error(f"Error: {e}")