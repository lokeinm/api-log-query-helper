import pathlib
import yaml
from PIL import Image
from jinja2 import Environment, FileSystemLoader

def render_prompt(template_path: pathlib.Path, context: dict) -> str:
    """Render a Jinja2 template with the given context."""
    env = Environment(loader=FileSystemLoader(template_path.parent))
    tmpl = env.get_template(template_path.name)
    return tmpl.render(**context)

def generate_images(prompt_file: pathlib.Path, out_dir: pathlib.Path, cfg: dict, stub: bool = False):
    """Generate images based on a YAML prompt file.

    Args:
        prompt_file: Path to a YAML file containing scene prompts.
        out_dir: Directory where generated PNG files will be written.
        cfg: Dictionary of configuration options (e.g., model path). Unused in stub mode.
        stub: If True, creates placeholder images instead of running a diffusion model.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    prompts = yaml.safe_load(prompt_file.read_text())

    for key, txt in prompts.items():
        if stub:
            img = Image.new("RGB", (512, 512), color=(128, 128, 128))
        else:
            raise NotImplementedError("Diffusion pipeline not implemented")
        img.save(out_dir / f"{key}.png")
