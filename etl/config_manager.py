import yaml
import logging

"""
Reads a config file
"""
def load_config(config_file="config.yaml"):
    with open(config_file, "r") as f:
        return yaml.safe_load(f)

"""
Logging based on configuration file 
"""
def setup_logging(log_file):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(module)s | %(message)s",
        handlers=[logging.FileHandler(log_file), logging.StreamHandler()]
    )
