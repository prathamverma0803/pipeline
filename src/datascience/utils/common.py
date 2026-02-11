import os
import yaml
from src.datascience import logger
import json
import joblib
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import Any
from box.exceptions import BoxValueError


@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    try:
        with open(path_to_yaml) as yaml_file:
            content= yaml.safe_load(yaml_file)
            logger.info(f"Yaml file {path_to_yaml} loaded succesfully.")
            return ConfigBox(content)
    except BoxValueError:
        raise ValueError("Yaml file is empty")
    except Exception as e:
        raise e




@ensure_annotations
def create_directories(path_to_directories: list, verbose=True):
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logger.info(f"created directlry at: {path}")


@ensure_annotations
def save_json(path: Path, data: dict):
    
    with open(path, 'w') as f:
        json.dump(data, f, indent=4)
    logger.info(f"Json file saved succesfull at: {path}")


@ensure_annotations
def load_json(path: Path) -> ConfigBox:
    
    with open(path) as f:
        content= json.load(f)
    
    logger.info(f"json file loaded succesfully form: {path}")
    return ConfigBox(content)


@ensure_annotations
def save_lib(data: Any, path: Path):
    joblib.dump(value=data, path=path)
    logger.info(f"Binary file saved at: {path}")
    return data




