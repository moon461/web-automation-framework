import yaml
import os


def read_yaml(yamlpath):
    with open(os.getcwd() + "/"+yamlpath, mode='r', encoding='utf-8') as f:
        return yaml.safe_load(f)
