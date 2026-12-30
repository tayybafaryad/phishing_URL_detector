from urllib.parse import urlparse
import re
import tldextract

def extract_url_features(url):
    url = str(url).strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    url = re.sub(r"(?i)(https?://)www\.", r"\1", url, count=1)

    p = urlparse(url)
    host = p.hostname or ""
    ext = tldextract.extract(host)

    letters = sum(c.isalpha() for c in url)
    digits = sum(c.isdigit() for c in url)
    domain = host[:host.rfind(".")] if "." in host else host
    runs = re.findall(r"[A-Za-z]+|[0-9]+|[^A-Za-z0-9]+", domain)

    return {
        "URLLength": len(url),
        "DomainLength": len(host),
        "IsDomainIP": int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host))),
        "TLD": ext.suffix,
        "CharContinuationRate": max((len(x) for x in runs), default=0) / max(len(domain), 1),
        "TLDLength": len(ext.suffix),
        "NoOfSubDomain": len(ext.subdomain.split(".")) if ext.subdomain else 0,
        "HasObfuscation": int("@" in url or "%" in url),
        "NoOfObfuscatedChar": url.count("%"),
        "ObfuscationRatio": url.count("%") / max(len(url), 1),
        "NoOfLettersInURL": letters,
        "LetterRatioInURL": letters / max(len(url), 1),
        "NoOfDegitsInURL": digits,
        "DegitRatioInURL": digits / max(len(url), 1),
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),
        "NoOfOtherSpecialCharsInURL": sum(
            not c.isalnum() and c not in ":/.-_@%=?&" for c in url
        ),
        "IsHTTPS": int(p.scheme == "https")
    }
