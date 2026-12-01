import time
from datetime import datetime

current_time = time.time()
first_line = (
    f"Seconds since January 1, 1970: {current_time:,.4f} "
    f"or {current_time:.2e} in scientific notation"
)
current_date = datetime.now().strftime("%b %d %Y")
print(first_line)
print(current_date)
