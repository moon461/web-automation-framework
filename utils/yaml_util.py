import os
import yaml

def read_yaml(yaml_path):
    """
    读取 YAML 文件工具
    :param yaml_path: 文件相对路径，如 'data/user.yaml'
    :return: 字典或列表
    """
    # 获取当前脚本所在目录的上一级（项目根目录）
    # 注意：这里假设 utils 在根目录下，如果不是，需要调整 path
    root_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(root_path, yaml_path)

    with open(full_path, encoding='utf-8') as f:
        value = yaml.safe_load(f)
        return value