from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[3]


def load_config():
    config_path = PROJECT_ROOT / "config" / "settings.yaml"

    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def get_project_root():
    return PROJECT_ROOT
