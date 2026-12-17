#!/usr/bin/env python3
"""Request every http(s) address found in README.md, docs/ and weeks/ once and report the status.

Exit status 1 if any address fails for a reason other than a site that refuses scripts.
Usage: python3 scripts/check_links.py [--verbose]
"""
import concurrent.futures as cf, glob, os, re, sys, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
# Sites known to answer 403 to scripts although the pages open in a browser.
SOFT = ('mathworks.com', 'datacamp.com')

def collect():
    files = [os.path.join(ROOT, 'README.md')] + sorted(glob.glob(os.path.join(ROOT, 'docs', '*.md'))) \
        + sorted(glob.glob(os.path.join(ROOT, 'weeks', '*.md')))
    urls = {}
    for f in files:
        for m in re.finditer(r'https?://[^\s)>\]`"\'<]+', open(f, encoding='utf8').read()):
            u = m.group(0).rstrip('.,;:')
            urls.setdefault(u, os.path.relpath(f, ROOT))
    return urls

def check(u):
    last = None
    for method in ('HEAD', 'GET'):
        try:
            req = urllib.request.Request(u, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=30) as r:
                return u, r.status
        except urllib.error.HTTPError as e:
            last = e.code
            if method == 'HEAD' and e.code in (403, 404, 405, 501): continue
            return u, e.code
        except Exception as e:
            last = type(e).__name__
            if method == 'HEAD': continue
    return u, last

def main():
    urls = collect()
    print('%d distinct addresses' % len(urls))
    bad, soft = [], []
    with cf.ThreadPoolExecutor(12) as ex:
        for u, s in ex.map(check, urls):
            ok = isinstance(s, int) and 200 <= s < 400
            if '--verbose' in sys.argv or not ok: print(s, u, '(%s)' % urls[u])
            if not ok:
                (soft if (s == 403 and any(h in u for h in SOFT)) else bad).append((u, s))
    print('failed: %d   refused scripts (403 on a known site): %d' % (len(bad), len(soft)))
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
