from pathlib import Path
import yaml

def test_load_example_topic(tmp_path):
    yaml_path = tmp_path / "example.yaml"
    yaml_path.write_text(
        "title: Your chart does not show your fate. It shows your operating system.\n"
        "hook: \"Your chart isn’t destiny—it's code.\"\n"
        "labels:\n  - shadow system\n  - emotional firewall\n  - truth engine\n  - precision mode\n  - power archive\n  - future signal\n  - wealth structure\n"
    )
    from scripts.config import TopicConfig
    cfg = TopicConfig.from_yaml(yaml_path)
    assert cfg.title.startswith("Your chart")
    assert "shadow system" in cfg.labels
