"""Build the optional Google service network list from Google's paired feeds."""
import argparse
import ipaddress as ip
import json
from datetime import datetime
from pathlib import Path

import service_ips

PATH = Path(__file__).with_suffix('.json')
URL = 'https://www.gstatic.com/ipranges/{}.json'
GUIDE = 'https://docs.cloud.google.com/vpc/docs/configure-private-google-access'


def canonical(values):
    families = {4: [], 6: []}
    for value in values:
        n = ip.ip_network(value, strict=True)
        if not n.is_global or n.is_multicast or not n.prefixlen:
            raise ValueError(f'非公网单播网段 {value}')
        families[n.version].append(n)
    if not all(families.values()):
        raise ValueError('Google 上游缺少 IPv4 或 IPv6，暂停发布')
    return [n for group in families.values() for n in ip.collapse_addresses(group)]


def subtract(owned, cloud):
    """Remove complete IP intervals, not just identical CIDR strings."""
    remaining = list(owned)
    for cut in cloud:
        updated, consumed = [], 0
        for net in remaining:
            if net.version != cut.version or not cut.overlaps(net):
                updated.append(net)
            elif net.subnet_of(cut):
                consumed += net.num_addresses
            else:
                updated.extend(net.address_exclude(cut))
                consumed += cut.num_addresses
        if consumed != cut.num_addresses:
            raise ValueError(f'云地址超出 Google 总范围 {cut}')
        remaining = updated
    return sorted(remaining, key=lambda n: (n.version, n))


def snapshot(payloads):
    info = {}
    for key in ('goog', 'cloud'):
        obj = payloads[key]
        if not obj.get('syncToken') or not obj.get('creationTime'):
            raise ValueError('Google 源缺少版本或时间')
        datetime.fromisoformat(obj['creationTime'].replace('Z', '+00:00'))
        if info and (info['time'], info['token']) != (obj['creationTime'], obj['syncToken']):
            raise ValueError('Google 两份源批次不一致，请稍后重试')
        info.update(time=obj['creationTime'], token=obj['syncToken'])
        values = []
        for item in obj['prefixes']:
            keys = [k for k in ('ipv4Prefix', 'ipv6Prefix') if k in item]
            if len(keys) != 1 or ip.ip_network(item[keys[0]]).version != int(keys[0][3]):
                raise ValueError('上游 Google 网段字段异常')
            values.append(item[keys[0]])
        info[key] = list(map(str, canonical(values)))
    return info


def calculate(data):
    nets = subtract(canonical(data['goog']), canonical(data['cloud']))
    if {n.version for n in nets} != {4, 6}:
        raise ValueError('Google-IP 缺少完整的双栈结果')
    return [('IP-CIDR' if n.version == 4 else 'IP-CIDR6', str(n)) for n in nets]


def read(root):
    return json.loads((root / 'tools/google_ip.json').read_text(encoding='utf-8'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Directory containing goog.json and cloud.json')
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    payloads = {name: json.loads((args.source / (name + '.json')).read_bytes()
                                 if args.source else service_ips.fetch(URL.format(name)))
                for name in ('goog', 'cloud')}
    data = snapshot(payloads)
    current = json.loads(PATH.read_text(encoding='utf-8')) if PATH.exists() else None
    result = calculate(data)
    if current and calculate(current) == result:
        print(f'Google-IP 范围未变化，合计 {len(result)} 条')
        return
    # Do not silently deploy a severely truncated or inconsistent feed.
    if current:
        if int(data['token']) < int(current['token']):
            raise ValueError('拒绝使用早于已发布快照的源')
        for key in ('goog', 'cloud'):
            for version in (4, 6):
                def size(source):
                    return sum(n.num_addresses for n in canonical(source[key]) if n.version == version)
                if not 0.75 <= size(data) / size(current) <= 1.25:
                    raise ValueError(f'{key} IPv{version} 地址总量变化超过 25%，请人工核对')
    print(f"Google-IP {data['time']} · {len(result)} 条")
    if args.write:
        PATH.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
