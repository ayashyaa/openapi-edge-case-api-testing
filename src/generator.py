def generate(operation):
    low, high = operation['minimum'], operation['maximum']
    if high - low < 2:
        raise ValueError('PoC requires an interior integer value')
    values = [('valid', (low + high) // 2, None), ('boundary_min', low, None), ('boundary_max', high, None), ('invalid_min', low - 1, 'minimum'), ('invalid_max', high + 1, 'maximum')]
    return [{'id': name, 'payload': {'age': value}, 'field': 'age', 'constraint': constraint, 'expected_status': [400, 422] if constraint else [201]} for name, value, constraint in values]
