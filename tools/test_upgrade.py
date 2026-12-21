"""Trace parsing, feed integrity and DNS review tests. No network access."""
import ipaddress as ip
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import boundaries
import check
import dns_report
import google_ip
import surge_trace
import voice_ip


class FeedTests(unittest.TestCase):
    def test_difference_splits_ipv4_and_ipv6(self):
        nets = list(map(ip.ip_network,['8.0.0.0/8','2001:4860::/32']))
        cut = list(map(ip.ip_network,['8.0.0.0/9','2001:4860:8000::/33']))
        kept = google_ip.subtract(nets,cut)
        self.assertEqual(list(map(str,kept)),['8.128.0.0/9','2001:4860::/33'])
        with self.assertRaises(ValueError):
            google_ip.subtract(nets,[ip.ip_network('9.0.0.0/8')])

    def test_mixed_snapshots_rejected(self):
        snap = dict(syncToken='1',creationTime='2026-01-01T00:00:00',
                    prefixes=[dict(ipv4Prefix='8.0.0.0/8'),dict(ipv6Prefix='2001:4860::/32')])
        with self.assertRaises(ValueError):
            google_ip.snapshot(dict(goog=snap,cloud=dict(snap,syncToken='2')))
        with self.assertRaises(ValueError):
            voice_ip.snapshot(snap)

    def test_google_exclusion_and_exact_reconstruction(self):
        data = google_ip.read(check.ROOT)
        service = [ip.ip_network(c) for _,c in google_ip.calculate(data)]
        cloud = google_ip.canonical(data['cloud'])
        self.assertFalse(any(a.overlaps(b) for a in service for b in cloud if a.version==b.version))
        self.assertEqual(google_ip.canonical(service+cloud),google_ip.canonical(data['goog']))
        self.assertTrue(any(ip.ip_address('8.8.8.8') in net for net in service))
        self.assertTrue((check.ROOT/'Bundles/DomainSet/Google.list').is_file())
        self.assertFalse((check.ROOT/'Bundles/DomainSet/Google-IP.list').exists())

    def test_voice_keeps_exact_address_set(self):
        _,original=voice_ip.load(check.ROOT)
        lines=(check.ROOT/'Bundles/RuleSet/ChatGPT-Voice-IP.list').read_text().splitlines()
        actual=[ip.ip_network(s.split(',')[1]) for s in lines if s.startswith('IP-')]
        self.assertEqual(sum(n.num_addresses for n in actual),len(original))
        self.assertEqual({str(a) for net in actual for a in net},{v.split('/')[0] for k,v in original})

    def test_shared_suffix_guard(self):
        self.assertIn('googleapis.com',boundaries.check_scope())
        with self.assertRaises(ValueError):
            boundaries.check_scope(suffix_text='// ===BEGIN PRIVATE DOMAINS===\n// ===BEGIN ICANN DOMAINS===\napple.com\n')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'Surge').mkdir()
            (root/'tools').mkdir()
            (root/'tools/shared_domains.json').write_text('{}')
            (root/'Surge/demo.list').write_text('DOMAIN-SUFFIX,github.io\n')
            with self.assertRaisesRegex(ValueError,'github.io'):
                boundaries.check_scope(root)

    def test_secondary_disagreement_never_silently_drops(self):
        rows=[('A','DOMAIN','a.test','已解析'),('B','DOMAIN-SUFFIX','b.test','后缀NXDOMAIN')]
        with patch.object(dns_report,'lookup_doh',return_value=('B','DOMAIN-SUFFIX','b.test','根域无记录(活区)')) as call:
            result,_,_=dns_report.confirm(rows,[],'google')
            self.assertEqual(call.call_count,1)
            self.assertEqual(call.call_args.kwargs['provider'],'cloudflare')
            self.assertEqual(result[1][-1],'解析器结果不一致')


class ReplayTests(unittest.TestCase):
    def test_surge_rendered(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'hosts.txt'
            path.write_text('demo.test:\n  sent: 13 KB\nexample.test:\n  received: 64 KB\n')
            self.assertEqual([r[0] for r in surge_trace.load_trace(path)],['demo.test','example.test'])
            path.write_text('Requests\n#10 [x] <OK> HTTPS demo.test:443 (foo)\n')
            self.assertEqual(surge_trace.load_trace(path)[0][0],'demo.test')

