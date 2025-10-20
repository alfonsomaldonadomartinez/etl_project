import os
from cryptography.fernet import Fernet

"""
Obtains an encriptor based on a given key
"""
def get_fernet(config):
    key_source = config["encryption"]["key_source"]
    if "env_var" in key_source:
        key = os.getenv(key_source["env_var"])
    elif "key_file" in key_source:
        with open(key_source["key_file"], "rb") as f:
            key = f.read().strip()
    else:
        raise ValueError("No encryption key configured.")
    return Fernet(key)

"""

"""
def encrypt_dataframe(df, fields, fernet):
    for field in fields:
        if field in df.columns:
            df[field] = df[field].astype(str).apply(lambda v: fernet.encrypt(v.encode()).decode())
    return df
