import pathlib
import yaml
from pydantic import BaseModel, Field
from typing import List

class TopicConfig(BaseModel):
    title: str
    hook: str
    labels: List[str] = Field(default_factory=list)

    @classmethod
    def from_yaml(cls, path: pathlib.Path) -> "TopicConfig":
        data = yaml.safe_load(path.read_text())
        return cls(**data)
