import json
from pathlib import Path


def report(results, output):
    summary = {status: sum(r['result'] == status for r in results) for status in ('PASS', 'FAIL', 'ERROR')}
    for row in results:
        print(f"{row['id']}: age={row['payload']['age']} HTTP={row['actual_status']} {row['result']} - {row['reason']}")
    print(summary)
    Path(output).write_text(json.dumps({'summary': summary, 'results': results}, indent=2), encoding='utf-8')
    return summary
