import yaml
from utils.logging_utils import *

# Loading application config file
with open("app.yaml", "r") as file:
    app_config = yaml.safe_load(file)
    # Print app configuration
    # print(f"Data from file: {app_config}")

logger = logging.getLogger(Path(__file__).name)
logger.debug(f"Loaded app.yaml")
