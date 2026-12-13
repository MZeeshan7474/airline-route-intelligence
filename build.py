from pathlib import Path
root=Path(__file__).parent
(root/'index.html').write_text((root/'template.html').read_text().replace('__MODEL_DATA__',(root/'model-data.json').read_text()))
