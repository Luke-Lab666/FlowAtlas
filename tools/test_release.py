"""Offline regression cases for subscription delivery and Surge matching."""
import ipaddress
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

import audit
import check
import regions
import verify_links


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / 'Surge/AI/A+B.list'
        self.path.parent.mkdir(parents=True)
        self.path.write_bytes(b'DOMAIN,example.com\n')
        for doc in verify_links.CATALOGS:
            (self.root / doc).touch()
        self.doc = self.root / 'CATALOG.md'
        self.url = check.RAW + 'Surge/AI/A%2BB.list'
        self.row = f'| [A+B](Surge/AI/A%2BB.list) | 1 | 0 | [原文]({self.url}) |\n'
        self.doc.write_text(self.row, encoding='utf-8')

    def test_encoded_paths_and_bad_rows(self):
        self.assertEqual(verify_links.index(self.root), {'Surge/AI/A+B.list': self.url})
        for bad in ('', self.row * 2, self.row.replace('/main/', '/other/'),
                    self.row.replace('%2B', '+'), self.row.replace(self.url, self.url + '?x'),
                    self.row.replace('A%2BB', 'A', 1)):
            self.doc.write_text(bad, encoding='utf-8')
            with self.assertRaises(ValueError, msg=bad):
                verify_links.index(self.root)

    def test_newlines_and_bom(self):
        for bad in (b'', b'DOMAIN,example.com', b'DOMAIN,example.com\r\n',
                    b'\xef\xbb\xbfDOMAIN,example.com\n'):
            self.path.write_bytes(bad)
            with self.assertRaises(ValueError):
                verify_links.index(self.root)

    @patch.object(verify_links, 'getproxies', return_value={'https': 'http://localhost'})
    @patch.object(verify_links, 'proxy_bypass', return_value=False)
    @patch.object(verify_links.time, 'sleep')
    @patch.object(verify_links, 'build_opener')
    def test_online_comparison(self, opener, sleep, bypass, proxies):
        data = self.path.read_bytes()
        with patch.object(verify_links, 'ROOT', self.root):
            for status, body, expected in ((200, data, True), (200, data[:-1], False),
                                           (200, data + b'x', False), (206, data, False)):
                def response(*args, **kwargs):
                    stream = BytesIO(body)
                    stream.status = status
                    return stream
                opener.return_value.open.side_effect = response
                row = verify_links.compare(('Surge/AI/A+B.list', self.url))
                self.assertEqual(row[-1] == '一致', expected)
            stream = BytesIO(data)
            stream.status = 200
            opener.return_value.open.side_effect = [TimeoutError(), stream]
            self.assertEqual(verify_links.compare(('Surge/AI/A+B.list', self.url))[-1], '一致')


class MatchingTests(unittest.TestCase):
    def test_first_match(self):
        base = check.load_rules()
        details = check.load_rules('Specific')
        for host, specific, main in (
            ('GAMEJOIN.roblox.com.', 'Game/RobloxGameplay', 'Game/Roblox'),
            ('drive.usercontent.google.com', 'Google/DriveDownload', 'Google/Drive'),
            ('osrecovery.apple.com', 'Apple/UpdateCatalog', 'Apple/SoftwareUpdate'),
            ('rr1---sn-example.googlevideo.com', 'Media/YouTubeVideoCDN', 'Media/YouTube'),
            ('msedge.b.dl.delivery.mp.microsoft.com', 'Microsoft/EdgeDelivery', 'Microsoft/WindowsUpdate'),
        ):
            for order, expected in (((details, base), f'Specific/{specific}.list'),
                                    ((base, details), f'Surge/{main}.list')):
                first = next(path for rules in order for path in audit.matches(host, rules))
                self.assertEqual(first, expected, host)
        self.assertEqual(list(audit.matches('www.roblox.com', details)), [])
        self.assertEqual(list(audit.matches('www.roblox.com', base)), ['Surge/Game/Roblox.list'])

    def test_ip_literals(self):
        for literal, expected in (('1.0.1.1', 'CN-IPv4.list'), ('2001:250::1', 'CN-IPv6.list'),
                                  ('192.0.2.1', None), ('2001:db8::1', None)):
            address = ipaddress.ip_address(literal)
            hits = [p.name for p in regions.ROOT.glob(f'*-IPv{address.version}.list')
                    for line in p.read_text().splitlines()
                    if address in ipaddress.ip_network(line.split(',')[1])]
            self.assertEqual(hits, [expected] if expected else [])
