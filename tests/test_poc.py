import json
from threading import Thread
from http.server import HTTPServer
import httpx
import pytest
from src.parser import load_operation
from src.generator import generate
from src.validator import validate
from src.cli import run
from demo.app import make_handler

SPEC = 'demo/openapi.yaml'


def test_yaml_parser():
    op = load_operation(SPEC)
    assert (op['method'], op['path'], op['minimum'], op['maximum']) == ('POST', '/users', 18, 65)


def test_json_parser(tmp_path):
    import yaml
    from pathlib import Path
    file = tmp_path / 'spec.json'
    file.write_text(json.dumps(yaml.safe_load(Path(SPEC).read_text())))
    assert load_operation(file) == load_operation(SPEC)


def test_generator():
    cases = generate(load_operation(SPEC))
    assert [c['payload']['age'] for c in cases] == [41, 18, 65, 17, 66]
    assert cases == generate(load_operation(SPEC))
    assert cases[-2]['constraint'] == 'minimum'
    assert cases[-1]['constraint'] == 'maximum'


def test_schema_mismatch():
    op = load_operation(SPEC)
    assert validate(op, generate(op)[0], httpx.Response(201, json={'id': 'bad', 'age': 41}))[0] == 'FAIL'


def test_unexpected_500():
    op = load_operation(SPEC)
    assert validate(op, generate(op)[-1], httpx.Response(500))[0] == 'FAIL'


@pytest.mark.parametrize('buggy,expected', [(False, {'PASS': 5, 'FAIL': 0, 'ERROR': 0}), (True, {'PASS': 3, 'FAIL': 2, 'ERROR': 0})])
def test_end_to_end(tmp_path, buggy, expected):
    server = HTTPServer(('127.0.0.1', 0), make_handler(buggy))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        output = tmp_path / 'report.json'
        assert run(SPEC, f'http://127.0.0.1:{server.server_port}', output) == expected
        assert json.loads(output.read_text())['summary'] == expected
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
