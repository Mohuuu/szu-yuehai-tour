"""Restore the tour's images and video chunks. Existing changes are preserved."""
from pathlib import Path
import hashlib, json, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
root = Path(__file__).resolve().parent
url = 'https://liyuan-yuehai.amusingdance64.chatgpt.site/'

def fetch(item):
    name, digest = item
    dest = (root / 'web' / name).resolve()
    if root / 'web' not in dest.parents:
        raise ValueError(name)
    if dest.exists():
        if hashlib.sha256(dest.read_bytes()).hexdigest() == digest:
            return
        raise ValueError(f'Local changes detected in {dest}')
    dest.parent.mkdir(exist_ok=True, parents=True)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url + name, timeout=90) as r:
                data = r.read()
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError(name)
            break
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)
    with dest.open('xb') as f:
        f.write(data)
    print(name)

if __name__ == '__main__':
    files = json.loads((root / 'media.json').read_text())
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(fetch, files.items()))
    print(f'{len(files)} media files verified')
