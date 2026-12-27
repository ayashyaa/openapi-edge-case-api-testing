from jsonschema import Draft4Validator
import httpx


def validate(operation, case, response):
    if isinstance(response, httpx.RequestError):
        return 'ERROR', str(response)
    if response.status_code not in case['expected_status']:
        return 'FAIL', f'Unexpected HTTP {response.status_code}'
    declared = operation['responses'].get(str(response.status_code))
    if declared is None:
        return 'FAIL', 'Undocumented status code'
    schema = declared.get('content', {}).get('application/json', {}).get('schema')
    if schema:
        try:
            body = response.json()
        except ValueError:
            return 'FAIL', 'Response is not JSON'
        errors = list(Draft4Validator(schema).iter_errors(body))
        if errors:
            return 'FAIL', errors[0].message
    return 'PASS', 'Response matches expected contract'
