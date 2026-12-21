"""Check domain ownership boundaries independently from DNS liveness."""
import argparse
import json
import urllib.request
from pathlib import Path
from collections import defaultdict

import check

PSL = 'https://publicsuffix.org/list/public_suffix_list.dat'
GOOGLE = 'https://www.google.com/supported_domains'
ROOT = Path(__file__).parent
# Sites under these roots must not be captured in bulk, even from atomic files.
BLOCKED = frozenset('github.io pages.dev workers.dev vercel.app netlify.app herokuapp.com azurewebsites.net blob.core.windows.net cloudfront.net amazonaws.com aliyuncs.com myqcloud.com windows.net trafficmanager.net azureedge.net fastly.net akamaihd.net akamaiedge.net gov.cn com.cn co.uk com.au appspot.com run.app'.split())


def review_map(root=check.ROOT):
    return json.loads((root/'tools/shared_domains.json').read_text(encoding='utf-8'))


def ranges(root):
    result = defaultdict(list)
    for folder in ('Surge', 'Specific', 'Bundles/RuleSet'):
        for p in sorted((root / folder).rglob('*.list')):
            for line in p.read_text(encoding='utf-8').splitlines():
                if line.startswith('DOMAIN-SUFFIX,'):
                    result[line.split(',')[1]].append(p.relative_to(root).as_posix())
    return result


def check_scope(root=check.ROOT, *, suffix_text=None):
    hosts, reviewed = ranges(root), review_map(root)
    rejected = BLOCKED.intersection(hosts)
    if rejected:
        raise ValueError('禁止整域接管共享基础设施 ' + ', '.join(sorted(rejected)))
    unused = reviewed.keys() - hosts.keys()
    if unused or any(not isinstance(v,str) or not v.strip() for v in reviewed.values()):
        raise ValueError(f'共享范围说明与文件不一致 {sorted(unused)}')
    if suffix_text is not None:
        if '===BEGIN PRIVATE DOMAINS===' not in suffix_text or '===BEGIN ICANN DOMAINS===' not in suffix_text:
            raise ValueError('Public Suffix List 不完整')
        psl = {s.strip().lower() for s in suffix_text.splitlines() if s and not s.startswith('//')}
        unreviewed = sorted(h for h in hosts if (h in psl or '*.' + h in psl) and h not in reviewed)
        if unreviewed:
            raise ValueError('共享后缀需要人工核对 ' + ', '.join(unreviewed))
    return {key:hosts[key] for key in reviewed}


def supported(text, root=check.ROOT):
    suffixes = set(text.lower().split())
    if len(suffixes) < 100 or '.google.com' not in suffixes:
        raise ValueError('Google 搜索官方域名清单异常')
    current = set((root / 'Bundles/DomainSet/Google.list').read_text().splitlines())
    return sorted(suffixes - current - {'.google.cn'})


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent':'FlowAtlas rules review (+https://github.com/Luke-Lab666/FlowAtlas)'})
    with urllib.request.urlopen(req,timeout=25) as response:
        return response.read().decode('utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    print('已标注需注意的后缀', len(check_scope(suffix_text=fetch(PSL) if args.online else None)))
    if args.online:
        missing = supported(fetch(GOOGLE))
        if missing:
            raise SystemExit('Google 新增待核验域名 ' + ', '.join(missing))
        print('已核对 Google 搜索后缀，排除整域 google.cn')
