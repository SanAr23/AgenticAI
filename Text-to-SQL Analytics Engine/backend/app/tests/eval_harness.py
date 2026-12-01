import json
import sqlglot
from pathlib import Path
from ..core.sql_generator import SQLGenerator
from ..core.sql_validator import validate
from ..core.sql_executor import execute

GT = Path(__file__).resolve().parent / 'ground_truth' / 'queries.jsonl'

def load_gt():
    return [json.loads(l) for l in GT.read_text().splitlines() if l.strip()]

def main():
    gen = SQLGenerator()
    gts = load_gt()
    total = len(gts)
    exec_ok = 0
    exact_match = 0
    for ex in gts:
        nl = ex['question']
        sql = gen.generate(nl, [], limit=1000)
        try:
            vsql = validate(sql, limit=1000)
            rows, _ = execute(vsql)
            exec_ok += 1
        except Exception as e:
            vsql = None
        try:
            if sqlglot.parse_one(sql, read='sqlite').sql(dialect='sqlite') == sqlglot.parse_one(ex['sql'], read='sqlite').sql(dialect='sqlite'):
                exact_match += 1
        except Exception:
            pass
    print(f'Execution Accuracy: {exec_ok}/{total} = {exec_ok/total:.2%}')
    print(f'Exact Match: {exact_match}/{total} = {exact_match/total:.2%}')

if __name__ == '__main__':
    main()
