"""Pin the OpenAI voice network feed separately from domain and AI bundles."""
import argparse
import ipaddress as ip
import json
from datetime import datetime
from pathlib import Path

import service_ips

URL = "https://openai.com/chatgpt-voice.json"
PATH = Path(__file__).with_suffix(".json")


def snapshot(obj):
    datetime.fromisoformat(obj["creationTime"].replace('Z', '+00:00'))
    values = []
    for entry in obj['prefixes']:
        keys = [k for k in ('ipv4Prefix', 'ipv6Prefix') if k in entry]
        if len(keys) != 1:
            raise ValueError('语音网段字段异常')
        network = ip.ip_network(entry[keys[0]], strict=True)
        if network.version != int(keys[0][3]) or not network.is_global or network.num_addresses != 1:
            raise ValueError('语音服务地址范围变化，需先复核')
        values.append(network)
    if not values or len(set(values)) != len(values):
        raise ValueError('语音地址为空或重复')
    return {'time': obj['creationTime'], 'hosts': [str(n) for n in sorted(values, key=lambda n: (n.version,n))]}


def load(root):
    data = json.loads((root / 'tools/voice_ip.json').read_text())
    rules = service_ips.parse_cidrs(('\n'.join(data['hosts']) + '\n').encode('ascii'))
    if any(ip.ip_network(v).num_addresses != 1 for v in data['hosts']):
        raise ValueError('语音地址必须为单个 IP')
    return data['time'], [tuple(line.split(',')[:2]) for line in rules]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    candidate = snapshot(json.loads(args.source.read_bytes() if args.source else service_ips.fetch(URL)))
    if PATH.exists():
        current = json.loads(PATH.read_text())
        if current['hosts'] == candidate['hosts']:
            print('语音地址未变化')
            return
        if candidate['time'] < current['time'] or not 0.75 <= len(candidate['hosts']) / len(current['hosts']) <= 1.25:
            raise ValueError('语音地址变化超过自动更新范围，请复核')
    print('语音地址', len(candidate['hosts']))
    if args.write:
        PATH.write_text(json.dumps(candidate, indent=2) + '\n')


if __name__ == '__main__':
    main()
