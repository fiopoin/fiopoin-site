"""Daily check that search engines and AI crawlers can reach all five sites (Raj, Dec 8, 2026).

For each site it fetches robots.txt, sitemap.xml, llms.txt, the home page and the newest story or
episode page with the user agents of the main search engines and AI crawlers, and checks that
robots.txt allows each of them. Any failure fails the run, which the daily indexing monitor reads.
"""
import re, sys, urllib.error, urllib.request, urllib.robotparser

SITES = ["https://uticamidstream.com/", "https://watercapitalwire.com/", "https://fiopoin.com/",
         "https://carbonenergynexus.com/", "https://evanaama.com/"]
AGENTS = {
    "Googlebot (Google, Gemini)": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "Bingbot (Bing, DuckDuckGo, Yahoo, Copilot, ChatGPT search)": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "DuckDuckBot": "DuckDuckBot/1.1; (+http://duckduckgo.com/duckduckbot.html)",
    "Applebot (Siri, Spotlight)": "Mozilla/5.0 (compatible; Applebot/0.1; +http://www.apple.com/go/applebot)",
    "YandexBot": "Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)",
    "GPTBot (OpenAI)": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.1; +https://openai.com/gptbot)",
    "OAI-SearchBot (ChatGPT search)": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot",
    "ClaudeBot (Anthropic)": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "Claude-SearchBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-SearchBot/1.0; +https://www.anthropic.com)",
    "PerplexityBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
    "meta-externalagent (Meta AI)": "meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)",
    "Amazonbot (Alexa)": "Mozilla/5.0 (compatible; Amazonbot/0.1; +https://developer.amazon.com/support/amazonbot)",
    "Generic browser (Grok, Brave and other agents)": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
}
ROBOT_TOKENS = ["Googlebot", "Google-Extended", "Bingbot", "DuckDuckBot", "Applebot", "YandexBot", "GPTBot", "OAI-SearchBot",
                "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "meta-externalagent",
                "Amazonbot", "CCBot", "MistralAI-User", "DuckAssistBot", "Grok", "xAI-Bot"]

def get(url, ua):
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")

fails = []
for site in SITES:
    browser = AGENTS["Generic browser (Grok, Brave and other agents)"]
    try:
        _, robots = get(site + "robots.txt", browser)
        rp = urllib.robotparser.RobotFileParser(); rp.parse(robots.splitlines())
        blocked = [t for t in ROBOT_TOKENS if not rp.can_fetch(t, site)]
        if blocked:
            fails.append(f"{site} robots.txt blocks {', '.join(blocked)}")
        _, smap = get(site + "sitemap.xml", browser)
        locs = re.findall(r"<loc>([^<]+)</loc>", smap)
        deep = [u for u in locs if "/news/" in u] or [u for u in locs if "/episodes/ep" in u]
        targets = [site, site + "llms.txt"] + (deep[-1:] if deep else [])
    except Exception as e:
        fails.append(f"{site} robots or sitemap unreachable: {e}")
        continue
    for name, ua in AGENTS.items():
        for u in targets:
            try:
                status, _ = get(u, ua)
                if status != 200:
                    fails.append(f"{name} got {status} on {u}")
            except Exception as e:
                fails.append(f"{name} failed on {u}: {e}")
    print(f"{site}: robots ok, {len(locs)} sitemap URLs, {len(targets)} pages x {len(AGENTS)} crawlers checked")

# Forwarding domains for evanaama.com must redirect permanently (301 or 308), so search engines
# credit evanaama.com (Raj, Dec 8, 2026). Checked over http and https without following redirects.
class _NoFollow(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None
_nf = urllib.request.build_opener(_NoFollow)
for dom in ["evanghimire.com", "evanandaama.com", "www.evanghimire.com", "www.evanandaama.com"]:
    for scheme in ("http", "https"):
        u = f"{scheme}://{dom}/"
        try:
            r = _nf.open(urllib.request.Request(u, headers={"User-Agent": AGENTS["Googlebot (Google, Gemini)"]}), timeout=30)
            fails.append(f"{u} did not redirect (status {r.status})")
        except urllib.error.HTTPError as e:
            loc = e.headers.get("Location", "")
            ok = e.code in (301, 308) and loc.startswith("https://evanaama.com")
            print(f"{u} -> {e.code} {loc}")
            if not ok:
                fails.append(f"{u} redirects with {e.code} to {loc or 'nowhere'} (want 301 to https://evanaama.com)")
        except Exception as e:
            fails.append(f"{u} unreachable: {e}")

if fails:
    print("FAILURES:"); [print(" ", f) for f in fails]
    sys.exit(1)
print("All five sites reachable by every crawler checked.")
