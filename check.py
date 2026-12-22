"""A transparent local exercise checker. Run only local code you choose to trust."""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def same(actual, expected, tolerance=1e-8):
    if isinstance(expected, bool) or expected is None:
        return actual is expected
    if isinstance(expected, (int,float)):
        return isinstance(actual,(int,float)) and not isinstance(actual,bool) and math.isfinite(actual) and math.isclose(actual,expected,rel_tol=tolerance,abs_tol=tolerance)
    if isinstance(expected, list):
        return isinstance(actual,list) and len(actual)==len(expected) and all(same(a,b,tolerance) for a,b in zip(actual,expected))
    if isinstance(expected, dict):
        return isinstance(actual,dict) and actual.keys()==expected.keys() and all(same(actual[k],expected[k],tolerance) for k in expected)
    return type(actual) is type(expected) and actual==expected


def evaluate(function, cases):
    failures=[]
    for case in cases:
        try:
            actual=function(*case['args'])
        except NotImplementedError:
            failures.append(f"{case['name']}: TODO")
        except Exception as error:
            if type(error).__name__ != case.get('raises'):
                failures.append(f"{case['name']}: unexpected {type(error).__name__}: {error}")
        else:
            if 'raises' in case:
                failures.append(f"{case['name']}: expected {case['raises']}, no error raised")
            elif not same(actual,case['expected'],case.get('tolerance',1e-8)):
                failures.append(f"{case['name']}: expected {case['expected']!r}, got {actual!r}")
    return failures


def load(path):
    spec=importlib.util.spec_from_file_location('learner_solution',path)
    if spec is None or spec.loader is None:
        raise ValueError('Expected a local Python file')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--list',action='store_true',help='List the shipped exercises')
    mode.add_argument('--solutions',action='store_true',help='Check the shipped reference implementations')
    mode.add_argument('--exercise',help='Check one starter by its two-digit exercise ID')
    parser.add_argument('--file',type=Path,help='Use your local implementation file with --exercise')
    args=parser.parse_args(argv)
    manifest=json.loads((ROOT/'curriculum.json').read_text())
    if args.file and not args.exercise:
        parser.error('--file requires --exercise')
    if not args.solutions and not args.exercise:
        for item in manifest['lessons']:
            print(f"{item['id']}  {item['title']}  {item['exercise']}")
        return 0
    items=manifest['lessons']
    if args.exercise:
        items=[item for item in items if item['id']==args.exercise]
        if not items:
            parser.error('Unknown exercise ID; use --list')
    failures=0
    for item in items:
        path=ROOT/'reference.py' if args.solutions else (args.file or ROOT/item['exercise'])
        try:
            module=load(path)
            function=getattr(module,item['function'])
            cases=json.loads((ROOT/item['cases']).read_text())
            problems=evaluate(function,cases)
        except Exception as error:
            problems=[f'{type(error).__name__}: {error}']
            cases=[]
        failures+=bool(problems)
        print(f"{'FAIL' if problems else 'PASS'} {item['id']} {item['title']} ({len(cases)} cases)")
        for problem in problems:
            print('  '+problem)
    return 1 if failures else 0


if __name__=='__main__':
    sys.exit(main())
