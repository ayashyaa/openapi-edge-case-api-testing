import json
from pathlib import Path
import yaml


def load_operation(filename):
    path = Path(filename)
    spec = json.loads(path.read_text(encoding='utf-8')) if path.suffix == '.json' else yaml.safe_load(path.read_text(encoding='utf-8'))
    if not str(spec.get('openapi', '')).startswith('3.0.'):
        raise ValueError('PoC supports OpenAPI 3.0 only')
    operation = spec['paths']['/users']['post']
    schema = operation['requestBody']['content']['application/json']['schema']
    age = schema['properties']['age']
    if age['type'] != 'integer' or 'age' not in schema['required']:
        raise ValueError('PoC requires a required integer age field')
    return {'path': '/users', 'method': 'POST', 'schema': schema, 'minimum': age['minimum'], 'maximum': age['maximum'], 'responses': operation['responses']}
