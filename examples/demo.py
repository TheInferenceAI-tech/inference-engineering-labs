"""Run from the repository root with python -m examples.demo."""
import json
from pathlib import Path
import reference

root = Path(__file__).resolve().parents[1]
for lesson in json.loads((root / 'curriculum.json').read_text())['lessons']:
    case = json.loads((root / lesson['cases']).read_text())[0]
    result = getattr(reference, lesson['function'])(*case['args'])
    print(lesson['id'], lesson['title'])
    print(json.dumps(result, sort_keys=True))
