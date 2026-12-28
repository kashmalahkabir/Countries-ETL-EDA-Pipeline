"""Run the whole pipeline: Extract -> Transform -> Load -> EDA."""
import logging

from eda import eda
from extract import extract
from load import load
from transform import transform

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

if __name__ == "__main__":
    # Step 1: Extract data from the source
    extract()
     # Step 2: Transform the data and load it into the destination
    load(transform())
    # Step 3: Perform Exploratory Data Analysis (EDA)
    eda()
