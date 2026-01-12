# appdata

Universal file opening for Python zipapps and directory execution.

## Usage

**Just copy `appdata.py` into your project directory.**
```python
# In your __main__.py or other module:
from AppDir import openfile

with openfile("config.json") as f:
    config = json.load(f)
```

Works whether you run as:
- `python project_dir/`
- `python project.pyz` (zipapp)

## Creating a zipapp
```bash
python -m zipapp project_dir -o app.pyz
```

