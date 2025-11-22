from pathlib import Path
import yaml
import logging.config

with open("logging_config.yaml", "r") as file:
    logging_config = yaml.safe_load(file)
    # Print logging info
    # print(logging_config)
    logging.config.dictConfig(logging_config)

logger = logging.getLogger(Path(__file__).name)
logger.debug(f"Initialized logging")
