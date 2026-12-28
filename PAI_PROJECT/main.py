"""Run the whole pipeline: Extract -> Transform -> Load -> EDA."""
import logging

from eda import eda
from extract import extract
from load import load
from transform import transform

# Configure logging to display pipeline execution messages.
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

if __name__ == "__main__":
    # Execute the ETL pipeline stages in sequence.
    extract()
    load(transform())
    eda()
