#!/usr/bin/env python3
"""Tells Bing about a project page: submits its sitemap to Bing Webmaster Tools and asks
Bing to crawl every page the sitemap lists. DuckDuckGo's results come from Bing's index, so
this is also how a new page gets found there.

  scripts/bing-submit.py <key-file> <sitemap-url> [<sitemap-url> ...]
  scripts/bing-submit.py <key-file> --status

<key-file> holds the API key from Bing Webmaster Tools (Settings > API access), and nothing
else. With --status it lists the sitemaps Bing has and what is left of the crawl quota.

The site in Bing Webmaster Tools is the whole host, https://kombuchelada.github.io/, so a
sitemap must be under it. Set BING_SITE to use another site. Standard library only.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = os.environ.get("BING_SITE", "https://kombuchelada.github.io/")
API = "https://ssl.bing.com/webmaster/api.svc/json/"


def call(key, method, params=None, body=None):
    """One call to the API. The key goes in the address, so the address is never printed."""
    query = urllib.parse.urlencode({**(params or {}), "apikey": key})
    request = urllib.request.Request(
        API + method + "?" + query,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read() or b"null")
    except urllib.error.HTTPError as error:
        sys.exit(f"{method}: Bing answered {error.code}: {error.read().decode()[:300]}")
    except urllib.error.URLError as error:
        sys.exit(f"{method}: could not reach Bing: {error.reason}")


def pages(sitemap):
    with urllib.request.urlopen(sitemap, timeout=30) as response:
        return list(dict.fromkeys(re.findall(r"<loc>([^<]+)</loc>", response.read().decode())))


def status(key):
    for feed in call(key, "GetFeeds", {"siteUrl": SITE})["d"]:
        print(f'  {feed["Url"]}  ({feed.get("UrlCount", "?")} pages, status {feed.get("Status", "?")})')
    quota = call(key, "GetUrlSubmissionQuota", {"siteUrl": SITE})["d"]
    print(f'Crawl requests left: {quota["DailyQuota"]} today, {quota["MonthlyQuota"]} this month')


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    key = open(argv[1]).read().strip()
    if argv[2] != "--status":
        for sitemap in argv[2:]:
            if not sitemap.startswith(SITE):
                sys.exit(f"{sitemap} is not under {SITE}")
            urls = pages(sitemap)
            if not urls:
                sys.exit(f"{sitemap} lists no pages")
            call(key, "SubmitFeed", body={"siteUrl": SITE, "feedUrl": sitemap})
            call(key, "SubmitUrlBatch", body={"siteUrl": SITE, "urlList": urls})
            print(f"Submitted {sitemap} and its {len(urls)} pages:")
            for url in urls:
                print(f"  {url}")
    print(f"Sitemaps Bing has for {SITE}:")
    status(key)


if __name__ == "__main__":
    main(sys.argv)
