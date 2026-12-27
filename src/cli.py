import argparse
import httpx
from .parser import load_operation
from .generator import generate
from .executor import execute
from .validator import validate
from .reporter import report


def run(spec, base_url, output):
    operation = load_operation(spec)
    results = []
    with httpx.Client(base_url=base_url, timeout=5) as client:
        for case in generate(operation):
            response = execute(client, operation, case)
            status, reason = validate(operation, case, response)
            results.append({**case, 'actual_status': getattr(response, 'status_code', None), 'result': status, 'reason': reason})
    return report(results, output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--spec', default='demo/openapi.yaml')
    parser.add_argument('--base-url', default='http://127.0.0.1:8000')
    parser.add_argument('--output', default='poc_report.json')
    args = parser.parse_args()
    summary = run(args.spec, args.base_url, args.output)
    raise SystemExit(1 if summary['FAIL'] or summary['ERROR'] else 0)
