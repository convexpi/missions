"""Pass the four captured SDK requests through the platform gate and the Docker grader.

Run after run_notebooks.py --kernel python3 --capture-dir DIR. Requires Node 24,
the lab and platform checkouts, and the Lab sandbox image. No credentials needed.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

EXPECTED = {
    'mission_01_overfitting': ['overfit-gridsearch', 'principled-single-factor'],
    'mission_03_alpha_discovery': ['ic-ir-composite'],
    'mission_05_real_data': ['real-data-inspired'],
}
WORKSPACE = Path(__file__).resolve().parents[2]

VALIDATE = """
import {readFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
const {validateForLanguage} = await import(pathToFileURL(process.argv[1]))
for (const {code, strategyName, language = 'python'} of JSON.parse(readFileSync(0, 'utf8'))) {
  const result = validateForLanguage(code, language)
  if (!result.ok) throw new Error(strategyName + ': ' + result.error)
}
"""


def load_payloads(directory):
    payloads = []
    for mission, names in EXPECTED.items():
        rows = json.loads((directory / (mission + '.json')).read_text())
        if [r['strategyName'] for r in rows] != names:
            raise ValueError(f'{mission}: expected {names}')
        for row in rows:
            if row['slug'] != 'ci-classroom' or row.get('language', 'python') != 'python':
                raise ValueError(f'{mission}: unexpected destination or language')
            if not 0 < len(row['code'].encode()) <= 50_000:
                raise ValueError(f'{mission}: empty or oversized submission')
        payloads.extend(rows)
    return payloads


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--lab', type=Path, default=WORKSPACE / 'lab')
    parser.add_argument('--platform', type=Path, default=WORKSPACE / 'platform')
    args = parser.parse_args()
    payloads = load_payloads(args.directory)
    validator = args.platform / 'web/lib/safety.ts'
    subprocess.run(['node', '--input-type=module', '-e', VALIDATE, str(validator)],
                   input=json.dumps(payloads), text=True, check=True)
    print(f'{len(payloads)} submissions passed the Platform validator.', flush=True)

    sys.path[:0] = [str(args.lab.resolve() / 'src'), str(args.lab.resolve() / 'deploy')]
    from convexpi.lab import SyntheticMarket
    from evaluation import grade_code, report_dict

    market = SyntheticMarket(n_stocks=100, n_days=1260, seed=73)
    for row in payloads:
        name = row['strategyName']
        report = grade_code(row['code'], 'python', market)
        fields = report_dict(report)
        for result in (report.is_result, report.oos_result):
            weights = result.weights
            gross = np.abs(weights).sum(axis=1)
            if (weights.shape[1] != market.n_stocks or not np.isfinite(weights).all()
                    or not 0 < gross.max() <= 1 + 1e-9):
                raise ValueError(f'{name}: invalid or inactive positions')
            if not len(result.daily_returns) or not np.isfinite(result.daily_returns).all():
                raise ValueError(f'{name}: missing or non-finite returns')
        if not np.isfinite([fields['is_sharpe'], fields['oos_sharpe']]).all():
            raise ValueError(f'{name}: non-finite report')
        print(f"{name}: {len(report.oos_result.daily_returns)} holdout returns, "
              f"OOS Sharpe {fields['oos_sharpe']:.3f}", flush=True)


if __name__ == '__main__':
    main()
