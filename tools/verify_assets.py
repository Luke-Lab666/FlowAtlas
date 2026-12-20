"""Recheck two public icon comparisons without following redirects or storing files."""
import hashlib
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, build_opener

ICONS = {
    "Hulu": (
        b"\x89PNG\r\n\x1a\n",
        "https://www.hulu.com/favicon.ico",
        "https://assetshuluimcom-a.akamaihd.net/h3o/icons/favicon.ico.png",
        "https://assets.huluim.com/h3o/icons/favicon.ico.png",
    ),
    "Netflix": (
        b"\x00\x00\x01\x00",
        "https://assets.nflxext.com/us/ffe/siteui/common/icons/nficon2023.ico",
        "https://cdn-0.nflximg.com/us/ffe/siteui/common/icons/nficon2023.ico",
        "https://cdn-1.nflximg.com/us/ffe/siteui/common/icons/nficon2023.ico",
        "https://cdn-2.nflximg.com/us/ffe/siteui/common/icons/nficon2023.ico",
    ),
}
LIMIT = 1024 * 1024


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(url):
    with build_opener(NoRedirect).open(url, timeout=15) as response:
        if response.status != 200:
            raise ValueError(f"HTTP {response.status}")
        return response.read(LIMIT + 1)


def verify(signature, *urls):
    reference = None
    for url in urls:
        data = fetch(url)
        if not (len(signature) < len(data) <= LIMIT and data.startswith(signature)):
            raise ValueError(f"图标格式或大小异常 {url}")
        if reference is None:
            reference = data
        elif data != reference:
            raise ValueError(f"图标与 {urls[0]} 不同 {url}")
    return hashlib.sha256(reference).hexdigest()


def main():
    failed = False
    for service, group in ICONS.items():
        try:
            digest = verify(*group)
        except (URLError, OSError, ValueError) as error:
            failed = True
            print(f"{service} 待人工复核 {error}")
        else:
            print(f"{service} {len(group) - 1} 个资源一致 SHA-256 {digest}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
