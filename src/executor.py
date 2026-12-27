import httpx


def execute(client, operation, case):
    try:
        return client.request(operation['method'], operation['path'], json=case['payload'])
    except httpx.RequestError as error:
        return error
