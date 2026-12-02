"""Small HTTP helper shared by the check scripts. Uses requests if installed, else urllib."""
from urllib.parse import urlparse

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
TIMEOUT = 20

try:
    import requests  # type: ignore
except ImportError:  # pragma: no cover
    requests = None


def normalize(url: str) -> str:
    url = (url or "").strip()
    if not url:
        return ""
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url.rstrip("/")


def root(url: str) -> str:
    p = urlparse(url)
    return f"{p.scheme}://{p.netloc}"


def fetch(url: str):
    """Return (status, final_url, text, error)."""
    try:
        if requests:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=TIMEOUT, allow_redirects=True)
            return r.status_code, r.url, r.text, ""
        import urllib.request
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, resp.geturl(), body, ""
    except Exception as e:  # noqa: BLE001 - record any failure as data
        status = getattr(getattr(e, "response", None), "status_code", "") or getattr(e, "code", "")
        return status, "", "", f"{type(e).__name__}: {str(e)[:120]}"
