
import re
import requests
import pandas as pd
import tldextract

try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None

from urllib.parse import urlparse, urljoin
from collections import Counter
from math import log2


def char_con_rate(domain):
    domain = domain.replace("www.", "", 1) if domain.startswith("www.") else domain

    if "." in domain:
        domain = domain[:domain.rindex(".")]

    ln = len(domain)

    if ln == 0:
        return 0

    chC, nmC, spC = 0, 0, 0
    maxCh, maxNm, maxSp = 0, 0, 0

    for ch in domain:
        if ch.isalpha():
            chC += 1
            if nmC > 0:
                maxNm = max(maxNm, nmC)
            elif spC > 0:
                maxSp = max(maxSp, spC)
            nmC, spC = 0, 0

        elif ch.isdigit():
            nmC += 1
            if chC > 0:
                maxCh = max(maxCh, chC)
            elif spC > 0:
                maxSp = max(maxSp, spC)
            chC, spC = 0, 0

        else:
            spC += 1
            if nmC > 0:
                maxNm = max(maxNm, nmC)
            elif chC > 0:
                maxCh = max(maxCh, chC)
            nmC, chC = 0, 0

    maxCh = max(maxCh, chC)
    maxNm = max(maxNm, nmC)
    maxSp = max(maxSp, spC)

    return (maxCh + maxNm + maxSp) / ln


def extract_phiusiil_features(url):
    url = str(url).strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""
    ext = tldextract.extract(url)
    tld = ext.suffix

    f = {
        "URLLength": len(url),
        "DomainLength": len(domain),
        "IsDomainIP": int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", domain))),
        "TLD": tld,
        "TLDLength": len(tld),
        "NoOfSubDomain": len(ext.subdomain.split(".")) if ext.subdomain else 0,
        "HasObfuscation": int("@" in url or "%" in url),
        "NoOfObfuscatedChar": url.count("%"),
        "ObfuscationRatio": url.count("%") / max(len(url), 1),
        "NoOfLettersInURL": sum(c.isalpha() for c in url),
        "LetterRatioInURL": sum(c.isalpha() for c in url) / max(len(url), 1),
        "NoOfDegitsInURL": sum(c.isdigit() for c in url),
        "DegitRatioInURL": sum(c.isdigit() for c in url) / max(len(url), 1),
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),
        "NoOfOtherSpecialCharsInURL": sum(not c.isalnum() for c in url),
        "IsHTTPS": int(parsed.scheme == "https"),
        "CharContinuationRate": char_con_rate(domain),
    }

    counts = Counter(url)
    entropy = -sum(
        (n / len(url)) * log2(n / len(url))
        for n in counts.values()
    )
    f["URLCharProb"] = entropy

    if BeautifulSoup is None:
        raise RuntimeError("BeautifulSoup is not installed.")

    f["Title"] = "0"

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"},
            allow_redirects=True
        )

        response.raise_for_status()
        if "bm-verify" in response.text.lower():
            raise RuntimeError(
                "Website blocked automated access (Bot Verification). "
                "Unable to analyze this URL reliably."
            )
        if "bm-verify" in response.text.lower():
            raise RuntimeError(
               "Website blocked automated access (Bot Verification). "
               "Unable to analyze this URL reliably."
    )

        html = response.text
        soup = BeautifulSoup(html, "html.parser")

        f["NoOfURLRedirect"] = len(response.history)
        f["LineOfCode"] = len(html.splitlines())
        f["LargestLineLength"] = max(
            (len(line) for line in html.splitlines()), default=0
        )

        f["HasTitle"] = int(soup.title is not None)
        f["Title"] = soup.title.get_text(strip=True) if soup.title else "0"

        f["HasDescription"] = int(
            soup.find("meta", attrs={"name": re.compile("description", re.I)}) is not None
        )
        f["HasFavicon"] = int(
            soup.find("link", rel=re.compile("icon", re.I)) is not None
        )
        f["NoOfiFrame"] = len(soup.find_all("iframe"))
        f["NoOfImage"] = len(soup.find_all("img"))
        f["NoOfCSS"] = len(soup.find_all("link", rel="stylesheet"))
        f["NoOfJS"] = len(soup.find_all("script"))

        f["HasPasswordField"] = int(
            soup.find("input", attrs={"type": "password"}) is not None
        )
        f["HasSubmitButton"] = int(
            soup.find("button", attrs={"type": "submit"}) is not None
            or soup.find("input", attrs={"type": "submit"}) is not None
        )
        f["HasHiddenFields"] = int(
            soup.find("input", attrs={"type": "hidden"}) is not None
        )

        f["HasExternalFormSubmit"] = 0
        f["HasSocialNet"] = 0
        f["HasCopyrightInfo"] = int("copyright" in html.lower())
        f["NoOfPopup"] = 0
        f["IsResponsive"] = int(
            soup.find("meta", attrs={"name": "viewport"}) is not None
        )
        f["Robots"] = 0
        f["Bank"] = 0
        f["Pay"] = 0
        f["Crypto"] = 0

        links = soup.find_all("a", href=True)
        internal = 0
        external = 0
        empty = 0

        page_host = (urlparse(response.url).hostname or "").lower()
        page_domain = tldextract.extract(
            page_host
        ).top_domain_under_public_suffix

        for link in links:
            href = link.get("href", "").strip()

            if not href or href == "#" or href.startswith("#"):
                empty += 1
                continue

            target = urlparse(urljoin(response.url, href))

            if target.scheme not in ("http", "https"):
                continue

            target_host = (target.hostname or "").lower()

            target_domain = tldextract.extract(
                target_host
            ).top_domain_under_public_suffix

            if page_domain and target_domain:
                same_domain = target_domain == page_domain
            else:
                same_domain = target_host == page_host

            if same_domain:
                internal += 1
            else:
                external += 1

        f["NoOfSelfRef"] = internal
        f["NoOfExternalRef"] = external
        f["NoOfEmptyRef"] = empty
        f["NoOfSelfRedirect"] = 0

    except requests.HTTPError as e:
        status = e.response.status_code if e.response is not None else "Unknown"

        if status == 403:
            raise RuntimeError(
                "Access forbidden (HTTP 403). Website blocked the request."
            ) from e

        elif status == 404:
            raise RuntimeError(
                "Page not found (HTTP 404). The requested URL does not exist."
            ) from e

        else:
            raise RuntimeError(
                f"HTTP error {status}: Unable to retrieve webpage."
            ) from e

    except requests.Timeout as e:
        raise RuntimeError(
            "Request timed out. Website took too long to respond."
        ) from e

    except requests.RequestException as e:
        raise RuntimeError(
            "Unable to connect to website. Please check your internet connection."
        ) from e

    unavailable = [
        "URLSimilarityIndex",
        "TLDLegitimateProb",
        "SpacialCharRatioInURL",
        "DomainTitleMatchScore",
        "URLTitleMatchScore",
    ]

    for col in unavailable:
        f[col] = float("nan")

    return f