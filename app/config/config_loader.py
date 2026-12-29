import yaml
import os
import re

from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class ConfigLoader:

    def __init__(self):
        print(Path(__file__).resolve().parent)

        config_path = (
            Path(__file__).resolve().parent / "sources.yaml"
        )

        with open(config_path) as file:
            self.config = yaml.safe_load(file)

        self.resolve_env(self.config)

    def resolve_env(self, value):

        if isinstance(value, dict):
            for key, item in value.items():
                value[key] = self.resolve_env(item)

        elif isinstance(value, list):
            return [
                self.resolve_env(item) for item in value
            ]

        elif isinstance(value, str):

            def replace(match):
                name = match.group(1)
                return os.getenv(name, match.group(0))

            return re.sub(r"\$\{([^}]+)\}", replace, value)

        return value

    def get_sources(self):
        return self.config["sources"]


    def get_source(self, name):
        return self.config["sources"].get(name)