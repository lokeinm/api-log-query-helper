def test_generate_one_scene(tmp_path):
    # Write a temporary prompt yaml
    prompt_yaml = tmp_path / "scene_prompt.yaml"
    prompt_yaml.write_text("scene_1: \"translucent skeleton with scorpion tail\"")
    cfg = {"model_path": "dummy"}
    from scripts.generate_images import generate_images
    generate_images(prompt_yaml, tmp_path / "out", cfg, stub=True)
    assert (tmp_path / "out" / "scene_1.png").exists()
