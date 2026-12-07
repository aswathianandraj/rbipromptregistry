
import yaml
from pathlib import Path


class PromptRegistry:

    def __init__(self, root):

        self.root = Path(root)

    def get(
        self,
        prompt_id,
        version
    ):

        file_path = (
            self.root /
            f"{prompt_id}_{version}.yaml"
        )

        with open(file_path) as f:

            return yaml.safe_load(f)
