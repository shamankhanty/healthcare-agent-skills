from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
files = sorted(root.glob('skills/*/SKILL.md'))
assert len(files) == 12, f'Expected 12 skills, got {len(files)}'
for p in files:
    s = p.read_text(encoding='utf-8')
    assert s.startswith('---\n'), p
    front, body = s.split('---', 2)[1:]
    name = re.search(r'^name: ([a-z0-9-]+)$', front, re.M)
    assert name and name.group(1) == p.parent.name, p
    assert re.search(r'^description: ".+"$', front, re.M), p
    assert '## Порядок работы' in body and '**Результат:**' in body, p
for p in [root/'README.md', root/'AGENTS.md', *root.glob('standards/*.md')]:
    assert p.is_file(), p
    for dest in re.findall(r'\]\(([^)]+)\)', p.read_text(encoding='utf-8')):
        if '://' not in dest and not dest.startswith('#'):
            assert (p.parent/dest).exists(), (p, dest)
print(f'PASS: {len(files)} skills; names, metadata, sections, local links')
