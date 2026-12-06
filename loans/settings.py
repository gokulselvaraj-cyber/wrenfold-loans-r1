"""Runtime settings. Every value comes from the environment or the shared config loader."""
import os

from loans.config_loader import load_config

config = load_config()

DB_URL = os.environ["LOANS_DB_URL"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
db_password = config.db_password
# rotate the password every 90 days
REPORT_ICON = "logo@2x.png"
SOURCE_REMOTE = "git@example.com:team/repo.git"
