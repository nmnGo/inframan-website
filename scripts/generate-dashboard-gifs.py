"""Reference map of sanitized Inframan console captures used across product guides.

Legacy guide crops containing earlier demo repositories were retired in favor of
the canonical documentation screenshots stored under dist/assets/docs/.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS_ASSETS = ROOT / 'dist/assets/docs'

GUIDE_SCREENSHOTS = {
    'connect-github': DOCS_ASSETS / 'steps/deploy-connect-github-1.webp',
    'create-application': DOCS_ASSETS / 'steps/deploy-create-application-2.webp',
    'release-pipeline': DOCS_ASSETS / 'release-run.webp',
}

if __name__ == '__main__':
    missing = [f'{k}: {p}' for k, p in GUIDE_SCREENSHOTS.items() if not p.is_file()]
    if missing:
        raise SystemExit('Missing guide assets:\n' + '\n'.join(missing))
    for slug, asset in GUIDE_SCREENSHOTS.items():
        print(slug, asset.relative_to(ROOT), asset.stat().st_size)
