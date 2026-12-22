"""Check local documentation, source hygiene and GitHub workflow declarations."""
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[1]
errors=[]
required=['README.md','LICENSE','CONTRIBUTING.md','CODE_OF_CONDUCT.md','SECURITY.md','CHANGELOG.md','MAINTAINERS.md','.github/CODEOWNERS','.github/workflows/check.yml','curriculum.json']
for name in required:
    if not (ROOT/name).is_file() or not (ROOT/name).stat().st_size:
        errors.append('Missing required file: '+name)
for path in ROOT.rglob('*'):
    relative=path.relative_to(ROOT)
    if any(part in {'.git','__pycache__','.venv'} for part in relative.parts):
        continue
    if path.is_symlink():
        errors.append('Symlink: '+str(relative))
    if path.is_dir():
        continue
    if path.name.startswith('.env') or path.suffix in {'.pem','.key','.dump'}:
        errors.append('Protected file: '+str(relative))
    if path.stat().st_size>500_000:
        errors.append('Unexpected large file: '+str(relative))
    if path.suffix in {'.py','.md','.json','.yml','.yaml','.svg'}:
        text=path.read_text()
        if re.search(r'(?:gh[pousr]_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----)',text):
            errors.append('Possible credential: '+str(relative))
        if relative != Path('tools/check_repository.py') and re.search(r'/home/inferenceai/|/root/|DATABASE_URL\s*=',text):
            errors.append('Internal runtime configuration: '+str(relative))
    if path.suffix=='.md':
        for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)',text):
            split=urlsplit(target)
            if split.scheme or split.netloc:
                if split.scheme and split.scheme!='https':
                    errors.append(f'Non-HTTPS link in {relative}: {target}')
                continue
            if not split.path:
                candidate=path
            else:
                candidate=(path.parent/unquote(split.path)).resolve()
            if not candidate.is_relative_to(ROOT):
                errors.append(f'Link escapes repository: {relative}: {target}')
            elif not candidate.exists():
                errors.append(f'Broken local link: {relative}: {target}')
            elif split.fragment and candidate.suffix=='.md':
                body=re.sub(r'```.*?```','',candidate.read_text(),flags=re.S)
                headings=re.findall(r'^#{1,6}\s+(.+)$',body,re.M)
                slugs=[re.sub(r'[^\w\- ]','',heading.lower()).strip().replace(' ','-') for heading in headings]
                if unquote(split.fragment) not in slugs:
                    errors.append(f'Unknown heading: {relative}: {target}')
    if '.github/workflows/' in str(relative) and path.suffix in {'.yml','.yaml'}:
        if 'pull_request_target:' in text or 'self-hosted' in text:
            errors.append('Unsafe workflow trigger/runner: '+str(relative))
        for action in re.findall(r'uses:\s*(\S+)',text):
            if not re.fullmatch(r'[\w.-]+/[\w./-]+@[0-9a-f]{40}',action):
                errors.append('Unpinned action: '+action)
        if 'contents: read' not in text:
            errors.append('Missing read-only token permission: '+str(relative))
manifest=json.loads((ROOT/'curriculum.json').read_text())
identifiers=[item['id'] for item in manifest['lessons']]
if len(identifiers)!=len(set(identifiers)):
    errors.append('Duplicate curriculum IDs')
for item in manifest['lessons']:
    for field in ['lecture','exercise','cases']:
        if field in item and not (ROOT/item[field]).is_file():
            errors.append('Missing curriculum resource: '+item[field])
for problem in errors:
    print(problem,file=sys.stderr)
if errors:
    sys.exit(1)
print(f'Repository checks passed: {len(manifest["lessons"])} curriculum entries; local links, metadata and source hygiene checked.')
