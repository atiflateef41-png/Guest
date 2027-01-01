# TEAM VDC — OB61 TURBO ALL-SERVER STRICT + HOST FALLBACK
# WEB-ONLY: no input(), no TUI. Everything runs from the browser.

import os, sys, json, uuid, random, secrets, time, hmac, hashlib, warnings, socket, threading, ipaddress, queue, string, base64, re
import requests, urllib3
from datetime import datetime
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

warnings.filterwarnings("ignore")
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
socket.setdefaulttimeout(6)
try:
    import urllib3.util.connection as _u3_conn
    _u3_conn.allowed_gai_family = lambda: socket.AF_INET
except Exception:
    pass

AES_KEY = b'4>!?DMF*4U+:T$.4'
AES_IV  = b'tru1*eN!tIC.b}j~'
DEFAULT_AES_KEY = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
DEFAULT_AES_IV  = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
CLIENT_SECRET = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
APP_VERSION = "2.136.1"
CLIENT_VERSION = "1.135.4"
CLIENT_VERSION_CODE = "2019118645"
RELEASE_TAG = "OB56"
UNITY_VERSION = "2018.4.12f1"
UNITY_UA = f"UnityPlayer/{UNITY_VERSION} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)"
EQUIP_UNITY_VERSION = "2022.3.47f1"
EQUIP_UA = "UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)"

ACCOUNTS_FILE = "accounts.json"
TOKEN_CACHE_FILE = "token_cache.json"
PROXY_FILE = "proxies.txt"
OWNER = "TEAM VDC"
BRAND = "TEAM VDC"
BIO_TEXT = "MADE BY TEAM VDC !!"

REGIONS = {
    "IND":"hi","BD":"bn","PK":"ur","ME":"ar","MENA":"ar","ID":"id","VN":"vi","TH":"th",
    "TW":"zh","SG":"en","LK":"en","CIS":"ru","RU":"ru","EU":"en","EUROPE":"en",
    "US":"en","USA":"en","NA":"en","BR":"pt","SAC":"es","CA":"en","MX":"es","LATAM":"es","AMERICA":"en"
}
REGION_LANG = {
    "BD":"bn","IND":"hi","IN":"hi","PK":"ur","SG":"en","ID":"id","ME":"ar","MENA":"ar",
    "CIS":"ru","RU":"ru","TH":"th","EU":"en","EUROPE":"en","US":"en","USA":"en",
    "SAC":"es","LK":"en","VN":"vi","BR":"pt","NA":"en","TW":"zh","CA":"en","MX":"es",
    "LATAM":"es","AMERICA":"en"
}
REGION_IP = {
    "IND":["49.36.0.0/14","117.192.0.0/12","106.51.0.0/16","27.107.0.0/16","103.241.0.0/16","182.64.0.0/11"],
    "BD":["27.147.128.0/17","37.111.192.0/19","114.130.0.0/17","115.127.0.0/17"],
    "PK":["39.32.0.0/11","111.68.96.0/19","182.176.0.0/12"],
    "ME":["2.88.0.0/13","5.100.0.0/14","37.104.0.0/13","94.200.0.0/13"],
    "MENA":["2.88.0.0/13","5.100.0.0/14","37.104.0.0/13"],
    "ID":["36.64.0.0/11","101.255.0.0/16","114.120.0.0/13","180.240.0.0/12"],
    "VN":["1.52.0.0/14","14.160.0.0/11","27.64.0.0/12","113.160.0.0/12"],
    "TH":["1.46.0.0/15","27.55.0.0/16","49.228.0.0/15","171.96.0.0/13"],
    "TW":["1.160.0.0/12","36.224.0.0/12","114.24.0.0/12"],
    "SG":["116.12.0.0/14","118.189.0.0/16","119.56.0.0/16"],
    "LK":["112.134.0.0/16","119.235.0.0/16"],
    "CIS":["2.92.0.0/14","5.136.0.0/13","31.128.0.0/12"],
    "RU":["2.92.0.0/14","5.136.0.0/13","31.128.0.0/12"],
    "EU":["2.16.0.0/12","5.144.0.0/14","62.0.0.0/12","80.0.0.0/11"],
    "EUROPE":["2.16.0.0/12","5.144.0.0/14","62.0.0.0/12","80.0.0.0/11"],
    "US":["3.0.0.0/9","8.0.0.0/12","24.0.0.0/10"],
    "USA":["3.0.0.0/9","8.0.0.0/12","24.0.0.0/10"],
    "NA":["3.0.0.0/9","8.0.0.0/12","24.0.0.0/10"],
    "CA":["3.0.0.0/9","24.0.0.0/10","99.224.0.0/11"],
    "MX":["187.128.0.0/10","201.128.0.0/10"],
    "LATAM":["186.0.0.0/10","190.0.0.0/11","200.0.0.0/11"],
    "BR":["177.0.0.0/13","186.192.0.0/12","189.0.0.0/11","200.96.0.0/12"],
    "SAC":["186.0.0.0/10","190.0.0.0/11","200.0.0.0/11"],
    "AMERICA":["3.0.0.0/9","8.0.0.0/12","186.0.0.0/10"],
}

AMERICA_REGIONS = {"AMERICA","US","USA","NA","BR","SAC","CA","MX","LATAM"}
LOGIN_REGION_OVERRIDES = {"BR":"SAC","CA":"NA","MX":"SAC","LATAM":"SAC","USA":"US"}
_CHOOSE_ALIASES = {
    "USA":"US","NA":"US","AMERICA":"US","EUROPE":"EU","CIS":"RU",
    "IND":"IND","IN":"IND","MENA":"ME","LATAM":"SAC","CA":"NA","MX":"SAC"
}
SPOOF_IP_HEADERS = str(os.environ.get("SPOOF_IP_HEADERS","1")).strip().lower() not in ("0","false","no","off")

OAUTH_HOSTS = [
    "https://100067.connect.garena.com",
    "https://ffmconnect.ppmainecoonghj.com",
    "https://connect.garena.com",
]

XOR_KEY = [0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30,0x31,0x37,
           0x30,0x30,0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30]

FIELD_22 = bytes.fromhex(
    "4747524501010100620200001052aa0d669c6a368f08338060d2ee0690053af8"
    "4a41edcd3558556ec10f24f46c93ac64ca41a16732c46a2cb071246a79b89290"
    "32f9e1b6f4ef331bd53cabf29b09b97349a46e9863c0314e1a0d80819fef8aab"
    "f03876b3d037db354a7ccb5c1bce96411fb3753f6f50e44c69c4ed617fa30efb"
    "8ffc0517ff2f636739be1f304d999cfd6fd48bf69454199794c3dc88f55a4bdb"
    "d66534d5a061359cdfd1fb680cd37918df9fdb3cf7d80067b0a3506c90063cf6"
    "2b2ccec11e23913a2fd7c4ef091331967bb518a5ad1e551146b90821be800883"
    "abadde39d6c80a5d798611466c748f075481806c5842ce45e6bd4e3368ec08fe"
    "2ec41ceb880cd86249eb71693f79f0bccf9e590c3fae12519fe08c7a1905d092"
    "7690109e0df28574bb14847225db1a59230e6662ed7730e15ff9a6c815cb41b4"
    "20edeada735a4b03e181037c37c2c850257311df2f07b0a56e759372cbd0268e"
    "3f13a292ee4373e38ab5096e0342a5e0d7fec6da2bbc265d74baadd2b24ee4f7"
    "4862f82c21d6694bac53f8ce80312a30068a6276a641c19b11d0305c6fe2f531"
    "ac7de578b29f543697f5c73663e6f23aa15277b6122dcd4d4171e38f9ac0b173"
    "f39c58416a16c5c1f4a35acd065ce78f449cf538a249339e763272d458e4ed86"
    "c976591a9c066b3a37111e44091eb6b5a795249f3e5145db022a6055f2cc6759"
    "36391312f688f89627845df222a91156555225be36f9714a0ba50246d0f003bd"
    "a3c9c1292ab73b4f79635ddd023218eda93a302d79e023404c14396544a930b9"
    "8ed54771aca7fec10d095587685b473e81a9619764fad9256529dcd6e911f4f4"
    "629612287d4ee3ec5389f6ec4ec020b0e2aac017232a9197be9e46239ce690fe"
    "5d4872b2e98e651510c971667f3aca8b59f3e9d50e43"
)
FIELD_108 = bytes.fromhex(
    "474752450101010082020000243aa1bf13554be33f0200f6d1767341689308bc"
    "b2ea6977a24ad323be3aad7b0f970045730779eb3f10f98ec4545e7fc20809af"
    "d8b9ac72e102d368fd113c6fdf63de2e115e752baf5f9de63ba60fcfad85e322"
    "d3b8f43f0acf550f20197c806017da72975385ac1b7b60af2a62d17c2cdd4d00"
    "bd79ba4f3ee333332f616c8ac050469ca0da21d28f747dfc1f4341d4cde7dc5a"
    "5b68077ae3193ce4b5af27f051136e7e89730aba2eee8815a8543347bbbb1cd2"
    "bec50fea4f3854a446515374517da113d03a6d5ba41fa40e92a210818dc16330"
    "162541af3cfbb64f959294ddfaffb6a2786008888443b5b62de9a66f935dfcb8"
    "131549899b44ba189660b994e37b05e11f1e6c8a87382334c77c5e6dc12dded7"
    "bdedb9162a20c67b8a68cd796eee4b1d4ccba7afbfb4f333dbd8c2e1244026b9"
    "3dceeb1e105c3ab5b8fc8a81b621a2fa4bb5c6ce3419f5f4a774a5d36d6e4f5a"
    "b1696320b06f00d15df1708f97c45d74fa320492ef57f3efecdc9a2c55e72f42"
    "3db2d801f0c2601f1d4840bd25154d8343af2213fdef18a0e8d8b3465e25a9c7"
    "d53fe048ba8df26ce698a67ae0417f44dd5f0a4800b191e335189b63a9a2e861"
    "bb2906a8965f7c600d2cd30fdc7f3ff76ca3a665236af3d8468e7e97abff75e7"
    "fa5c777e06f94fb7dec27e5895dbb1482c5edac0d152dc2980ca67861198eb4f"
    "c98192a460a4e84f36301bcda484ba20c7732a525581407670ca265c5515971f"
    "44a50b58f0ea226e0a6c787c471d8159933b973781354425723baba8ac941f92"
    "3980b361db944ae691bad32f7cfc0985516e102c9d6f8beab6952eda6109c423"
    "1439f2962a1698b9d5340b25d7c54eeeb3181f29727d5eea11d841344d22accc"
    "0c1fee17e91899dce883bcf1dde6860d8b8954925bd592014865185ac7fd86b4"
    "04189baaea684a857d98ed4b3ea0c2a7f8cdf3d86825"
)

DEVICE_POOL = [
    ("Asus ASUS_AI2501_B", "Android OS 12 / API-31 (SP1A.210812.016.C2)", "Adreno (TM) 640", "OpenGL ES 3.2"),
    ("Redmi Note 12 Pro", "Android OS 13 / API-33 (TP1A.220624.014)", "Adreno (TM) 618", "OpenGL ES 3.2"),
    ("Samsung SM-M135F", "Android OS 13 / API-33 (TP1A.220624.014)", "Mali-G68", "OpenGL ES 3.2"),
    ("Realme RMX3630", "Android OS 12 / API-31 (SP1A.210812.016)", "Adreno (TM) 610", "OpenGL ES 3.2"),
    ("Vivo V2149", "Android OS 13 / API-33 (TP1A.220624.014)", "Adreno (TM) 642L", "OpenGL ES 3.2"),
    ("OnePlus CPH2411", "Android OS 13 / API-33 (TP1A.220624.014)", "Adreno (TM) 730", "OpenGL ES 3.2"),
    ("Poco M4 Pro 5G", "Android OS 12 / API-31 (SP1A.210812.016)", "Mali-G57 MC2", "OpenGL ES 3.2"),
    ("Xiaomi Redmi Note 7", "Android OS 10 / API-29 (QKQ1.190910.002)", "Adreno (TM) 512", "OpenGL ES 3.2"),
    ("Infinix X6816", "Android OS 12 / API-31 (SP1A.210812.016)", "Mali-G57 MC2", "OpenGL ES 3.2"),
    ("Tecno KJ6", "Android OS 13 / API-33 (TP1A.220624.014)", "Mali-G52 MC2", "OpenGL ES 3.2"),
]

COOKIE_POOL = [
    "datadome=y23Z3X17pgkMHEt5zY8dqxC6BIf7WJMgC0RXNbqifHT7t9zajKe_hegFb1Ie9_7JixXpz7FRGVodOn~mWPk_NrqIIhUOXDYqKOahzoRQcyEy77GWEMcdA9_MqPJeM5qv",
    "datadome=oYpIhVco_RFvLHe_T9KFd5wuY0gcQuNfrlt4rHJY5QOkwv4TGt8gPMK32MbHuBdzJyfXnXlfzNZT_2tHr2kys8AMYT2~T71QP1S78_7Pdx4JLOXdSrflPT6cOX2vsyJh",
    "datadome=xJ8LmPnQvRtYbKc2dWfGhS4eZa9iUjM3oXpN6qT1vR7yL5kC8mB0nD4fH2gE6aJ",
    "datadome=zK9pQvRtYbKc2dWfGhS4eZa9iUjM3oXpN6qT1vR7yL5kC8mB0nD4fH2gE6aJmN8",
]

def region_group(region):
    reg = str(region or "").upper()
    if reg in ("IND","IN"): return "IND"
    if reg in AMERICA_REGIONS: return "AMERICA"
    return "OTHERS"

def _region_login_bases(region):
    grp = region_group(region)
    if grp == "IND":
        return ["https://loginbp.freefireind.in", "https://clientbp.freefireind.in", "https://loginbp.ppmainecoonghj.com"]
    return ["https://loginbp.ppmainecoonghj.com"]

def _region_client_bases(region):
    grp = region_group(region)
    if grp == "IND":
        return ["https://clientbp.freefireind.in", "https://clientbp.ppmainecoonghj.com"]
    if grp == "AMERICA":
        return ["https://client.us.freefiremobile.com"]
    return ["https://clientbp.ppmainecoonghj.com"]

def region_server(region): return _region_login_bases(region)[0]
def region_client(region): return _region_client_bases(region)[0]

def region_ip(region):
    reg = str(region or "IND").upper()
    cidrs = REGION_IP.get(reg) or REGION_IP["IND"]
    try:
        net = ipaddress.ip_network(random.choice(cidrs), strict=False)
        total = 2 ** (32 - net.prefixlen)
        if total <= 2: return str(net.network_address)
        return str(net.network_address + random.randint(1, total - 2))
    except Exception:
        return "27.59.76.116"

def apply_ip(h, ip):
    if not ip or not SPOOF_IP_HEADERS: return h
    h["X-Forwarded-For"] = ip; h["X-Real-IP"] = ip; h["Client-IP"] = ip
    return h

def _clean_base_url(url):
    base = str(url or "").strip().rstrip("/")
    for suffix in ("/MajorLogin","/GetLoginData","/ChooseNewbieChoice","/MajorRegister","/ChooseRegion"):
        if base.endswith(suffix): base = base[:-len(suffix)]; break
    if base and "://" not in base: base = f"https://{base}"
    return base

PROXIES = [None]
PROXY_LOCK = threading.Lock()
PROXY_STATE = {}
_PROXY_RR = [0]
PROXY_MAX_FAILS = 3
PROXY_TEST_TIMEOUT = float(os.environ.get("VDC_PROXY_TEST_TIMEOUT", "3.0") or "3.0")
SKIP_PROXY_CHECK = str(os.environ.get("VDC_SKIP_PROXY_CHECK", "0")).strip().lower() in ("1", "true", "yes", "on")


def _normalize_proxy(raw):
    p = str(raw or "").strip()
    if not p or p.startswith("#"):
        return None
    if "://" in p:
        return p
    parts = p.split(":")
    if len(parts) == 4 and parts[1].isdigit() and parts[3]:
        return f"http://{parts[2]}:{parts[3]}@{parts[0]}:{parts[1]}"
    if len(parts) == 2 and parts[1].isdigit():
        return f"http://{p}"
    if "@" in p:
        return f"http://{p}"
    return None


def _proxy_parts(p):
    scheme = "http"
    body = str(p)
    if "://" in body:
        scheme, body = body.split("://", 1)
    auth = None
    if "@" in body:
        cred, body = body.rsplit("@", 1)
        auth = "Basic " + base64.b64encode(cred.encode()).decode()
    host, _, port = body.partition(":")
    return scheme, host, int(port or 8080), auth


def _probe_proxy(p, timeout=None):
    timeout = timeout or PROXY_TEST_TIMEOUT
    try:
        scheme, host, port, auth = _proxy_parts(p)
        if scheme.startswith("socks"):
            return None
        t0 = time.time()
        s = socket.create_connection((host, port), timeout=timeout)
        try:
            s.settimeout(timeout)
            target = "100067.connect.garena.com:443"
            req = f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\nProxy-Connection: keep-alive\r\n"
            if auth:
                req += f"Proxy-Authorization: {auth}\r\n"
            req += "\r\n"
            s.sendall(req.encode())
            head = s.recv(160).split(b"\r\n", 1)[0]
            if b" 200" in head:
                return time.time() - t0
        finally:
            try:
                s.close()
            except Exception:
                pass
    except Exception:
        return None
    return None


def preflight_check(proxies, timeout=None):
    if not proxies:
        return []
    alive = []
    try:
        from concurrent.futures import ThreadPoolExecutor
        workers = min(48, max(8, len(proxies)))
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(_probe_proxy, p, timeout): p for p in proxies}
            for f, p in futs.items():
                try:
                    lat = f.result()
                except Exception:
                    lat = None
                if lat is not None:
                    alive.append((p, lat))
    except Exception:
        return []
    alive.sort(key=lambda x: x[1])
    return [p for p, _ in alive]


def load_proxies():
    global PROXIES
    if not os.path.exists(PROXY_FILE):
        PROXIES = [None]
        return
    raw = []
    try:
        with open(PROXY_FILE, "r", encoding="utf-8") as f:
            raw = [l.strip() for l in f if l.strip() and not l.lstrip().startswith("#")]
    except Exception:
        raw = []
    normalized = []
    seen = set()
    for p in raw:
        np_ = _normalize_proxy(p)
        if np_ and np_ not in seen:
            seen.add(np_)
            normalized.append(np_)
    if not normalized:
        PROXIES = [None]
        return
    if not SKIP_PROXY_CHECK:
        alive = preflight_check(normalized)
        if alive:
            normalized = alive
    PROXIES = normalized
    with PROXY_LOCK:
        PROXY_STATE.clear()
        for p in PROXIES:
            PROXY_STATE[p] = {"fails": 0, "ok": 0, "cooldown": 0.0}


def get_proxy():
    with PROXY_LOCK:
        if not PROXIES or PROXIES == [None]:
            return None
        now = time.time()
        healthy = []
        for p in PROXIES:
            st = PROXY_STATE.get(p)
            if st is None:
                healthy.append(p); continue
            if st.get("cooldown", 0.0) <= now and st.get("fails", 0) < PROXY_MAX_FAILS:
                healthy.append(p)
        if not healthy:
            ranked = sorted(PROXIES, key=lambda q: PROXY_STATE.get(q, {}).get("cooldown", 0.0))
            healthy = ranked[:max(1, len(ranked) // 4)]
            for p in healthy:
                st = PROXY_STATE.get(p)
                if st:
                    st["fails"] = 0
                    st["cooldown"] = 0.0
        i = _PROXY_RR[0] % len(healthy)
        _PROXY_RR[0] += 1
        return healthy[i]


def mark_proxy_ok(p):
    if p is None: return
    with PROXY_LOCK:
        st = PROXY_STATE.get(p)
        if st is None:
            PROXY_STATE[p] = {"fails": 0, "ok": 1, "cooldown": 0.0}
        else:
            st["ok"] = st.get("ok", 0) + 1
            st["fails"] = 0
            st["cooldown"] = 0.0


def mark_proxy_fail(p, weight=1):
    if p is None: return
    with PROXY_LOCK:
        st = PROXY_STATE.setdefault(p, {"fails": 0, "ok": 0, "cooldown": 0.0})
        st["fails"] = st.get("fails", 0) + weight
        base = min(45.0, 4.0 * (2 ** max(0, min(st["fails"] - 1, 4))))
        st["cooldown"] = time.time() + base + random.uniform(0.0, 1.5)


def proxy_dict(p):
    return {"http": p, "https": p} if p else None

_GATE_LOCK = threading.Lock()
_GATE_STATE = {}
_REG_LAST_SUCCESS = time.time()

REG_BURST = max(1.0, float(os.environ.get("VDC_REG_BURST", "3") or "3"))
REG_RATE = max(0.05, float(os.environ.get("VDC_REG_RATE", "1.4") or "1.4"))
DIRECT_BURST = 2.0
DIRECT_RATE = 0.65


def _gate_key(proxy): return proxy or "__direct__"
def _gate_budget(proxy):
    if proxy is None: return DIRECT_BURST, DIRECT_RATE
    return REG_BURST, REG_RATE


def _register_gate(proxy=None):
    key = _gate_key(proxy)
    burst, rate = _gate_budget(proxy)
    while True:
        now = time.time()
        sleep_for = 0.0
        with _GATE_LOCK:
            st = _GATE_STATE.get(key)
            if st is None:
                st = {"tokens": burst, "last": now, "pause": 0.0, "streak": 0}
                _GATE_STATE[key] = st
            if st["pause"] > now:
                sleep_for = min(st["pause"] - now, 0.4)
            else:
                st["tokens"] = min(burst, st["tokens"] + (now - st["last"]) * rate)
                st["last"] = now
                if st["tokens"] >= 1.0:
                    st["tokens"] -= 1.0
                    return
                sleep_for = min((1.0 - st["tokens"]) / rate, 0.35)
        time.sleep(sleep_for + random.uniform(0.005, 0.02))


def _register_429_hit(proxy=None):
    key = _gate_key(proxy)
    with _GATE_LOCK:
        st = _GATE_STATE.setdefault(key, {"tokens": 0.0, "last": time.time(), "pause": 0.0, "streak": 0})
        st["streak"] += 1
        n = st["streak"]
        pause = min(90.0, 3.0 * (1.8 ** (n - 1))) + random.uniform(0.5, 2.0)
        st["pause"] = max(st["pause"], time.time() + pause)
        st["tokens"] = 0.0
    mark_proxy_fail(proxy)


def _register_429_clear(proxy=None):
    key = _gate_key(proxy)
    with _GATE_LOCK:
        st = _GATE_STATE.get(key)
        if st and st["streak"] > 0:
            st["streak"] = max(0, st["streak"] - 1)


NET_LOCK = threading.Lock()
WORKING_OAUTH = None
BIO_QUEUE = queue.Queue()
HOST_SEM = {}
HOST_COOLDOWN = {}
COOLDOWN_BASE = 0.15
COOLDOWN_MAX = 1.0
_PROFILE_LOCK = threading.Lock()
_WORKING_LOGIN_PROFILE = {}


def _sem_for(host_key):
    with NET_LOCK:
        if host_key not in HOST_SEM:
            base = 8 if "connect" in host_key else (8 if "loginbp" in host_key else 12)
            n_prox = len([p for p in PROXIES if p])
            scale = max(1, min(8, n_prox // 6 + 1)) if n_prox else 1
            cap = min(128, base * scale)
            HOST_SEM[host_key] = threading.Semaphore(cap)
        return HOST_SEM[host_key]


def _wait_host(host_key):
    now = time.time(); cd = HOST_COOLDOWN.get(host_key, 0.0) - now
    if cd > 0: time.sleep(min(cd, 0.05) + random.uniform(0.001, 0.01))


def _mark_cooldown(host_key, mult=1.0):
    wait = min(COOLDOWN_MAX, COOLDOWN_BASE * mult) + random.uniform(0.0, 0.05)
    now = time.time()
    with NET_LOCK: HOST_COOLDOWN[host_key] = max(HOST_COOLDOWN.get(host_key, 0.0), now + wait)

STATE = {
    "ok":0, "retries":0, "total":0, "region":"BD", "active":0, "speed":0.0,
    "logs":[], "lock": threading.Lock(), "stop": threading.Event(),
    "accounts":[], "cache":{}, "worker_count": 6, "start_time": time.time(),
    "proxy_used": 0, "bio_ok": 0, "last_progress": time.time(),
}

def enc(plain, key=None, iv=None):
    return AES.new(key or AES_KEY, AES.MODE_CBC, iv or AES_IV).encrypt(pad(plain, 16))

def _aes_decrypt(d, key=None, iv=None):
    if not d or len(d) % 16 != 0: return d
    try:
        raw = AES.new(key or AES_KEY, AES.MODE_CBC, iv or AES_IV).decrypt(d)
        try: return unpad(raw, AES.block_size)
        except ValueError: return raw
    except Exception: return d

def ev(n):
    if n < 0: n &= (1 << 64) - 1
    out = bytearray()
    while True:
        b = n & 0x7F; n >>= 7
        if n: b |= 0x80
        out.append(b)
        if not n: break
    return bytes(out)

def build_proto(fields):
    parts = []
    for fn in sorted(int(k) for k in fields.keys()):
        v = fields[fn] if fn in fields else fields.get(str(fn))
        if v is None: continue
        if isinstance(v, dict) and not v: continue
        if isinstance(v, bool): parts.append(ev((fn << 3) | 0) + ev(int(v)))
        elif isinstance(v, int): parts.append(ev((fn << 3) | 0) + ev(v))
        elif isinstance(v, (str, bytes)):
            e = v.encode() if isinstance(v, str) else v
            parts.append(ev((fn << 3) | 2) + ev(len(e)) + e)
        elif isinstance(v, dict):
            sub = build_proto(v)
            parts.append(ev((fn << 3) | 2) + ev(len(sub)) + sub)
    return b''.join(parts)

def read_varint(buf, pos):
    res = 0; shift = 0
    while pos < len(buf):
        b = buf[pos]; pos += 1
        res |= (b & 0x7F) << shift
        if not (b & 0x80): return res, pos
        shift += 7
    raise ValueError("eof")

def parse_proto(buf):
    fields = {}; pos = 0
    while pos < len(buf):
        key, pos = read_varint(buf, pos)
        fnum = key >> 3; wire = key & 7
        if wire == 0:
            val, pos = read_varint(buf, pos)
            fields.setdefault(fnum, []).append(("varint", val))
        elif wire == 2:
            ln, pos = read_varint(buf, pos)
            fields.setdefault(fnum, []).append(("bytes", buf[pos:pos+ln])); pos += ln
        elif wire == 5: pos += 4
        elif wire == 1: pos += 8
        else: break
    return fields

def _parse_proto_try(raw):
    if not raw: return None
    out = {}; pos = 0; seen = 0
    try:
        while pos < len(raw):
            tag, pos = read_varint(raw, pos)
            if tag == 0: return None
            fn, wt = tag >> 3, tag & 7
            if fn == 0 or fn > 536870911: return None
            if wt == 0:
                v, pos = read_varint(raw, pos); out[fn] = v
            elif wt == 2:
                ln, pos = read_varint(raw, pos)
                if pos + ln > len(raw): return None
                val = raw[pos:pos+ln]; pos += ln
                nested = _parse_proto_try(val)
                if nested: out[fn] = nested
                else:
                    try: out[fn] = val.decode("utf-8")
                    except Exception: out[fn] = val.hex()
            elif wt == 5:
                if pos + 4 > len(raw): return None
                out[fn] = raw[pos:pos+4].hex(); pos += 4
            elif wt == 1:
                if pos + 8 > len(raw): return None
                out[fn] = raw[pos:pos+8].hex(); pos += 8
            else: return None
            seen += 1
        return out if seen else None
    except Exception: return None

def decode_response_proto(raw):
    if not raw: return None
    for off in (0, 64, 65, 48, 32, 16, 8, 4):
        if off >= len(raw): continue
        cand = _parse_proto_try(raw[off:])
        if cand: return cand
    for k, v in ((AES_KEY, AES_IV), (DEFAULT_AES_KEY, DEFAULT_AES_IV)):
        dec = _aes_decrypt(raw, k, v)
        if dec != raw:
            for off in (0, 64, 48, 32):
                if off >= len(dec): continue
                cand = _parse_proto_try(dec[off:])
                if cand: return cand
    return None

def bytes_to_str(b):
    try:
        s = b.decode("utf-8")
        if s and "\x00" not in s and sum(1 for c in s if c.isprintable()) / len(s) > 0.9: return s
    except Exception: pass
    return None

def find_proto(raw, require_token=False):
    for off in range(min(200, len(raw))):
        try: fields = parse_proto(raw[off:])
        except Exception: continue
        if require_token:
            if not any(wt == "bytes" and bytes_to_str(v) and bytes_to_str(v).startswith("eyJ")
                       for entries in fields.values() for wt, v in entries): continue
        return off, fields
    return None, None

def xor_open_id(oid):
    b = oid.encode()
    return bytes(c ^ XOR_KEY[i % len(XOR_KEY)] for i, c in enumerate(b))

def _sign_body(s):
    return hmac.new(CLIENT_SECRET.encode(), s.encode(), hashlib.sha256).hexdigest()

def _lang_for(region): return REGION_LANG.get(str(region or "BD").upper(), "en")

def generate_64hex_password():
    return "".join(random.choice("0123456789ABCDEF") for _ in range(64))

def generate_random_name(prefix="SILENT"):
    clean = (prefix or "SILENT").strip().rstrip("_").lower()
    chars = string.ascii_lowercase + string.digits
    return f"{clean}{''.join(random.choices(chars, k=4))}"

_LOCAL = threading.local()

def _local_sessions():
    d = getattr(_LOCAL, "sessions", None)
    if d is None:
        d = {}; _LOCAL.sessions = d
    return d

def new_session(proxy=None):
    cache = _local_sessions()
    s = cache.get(proxy)
    if s is not None:
        return s
    s = requests.Session(); s.trust_env = False; s.verify = False
    try:
        ad = requests.adapters.HTTPAdapter(pool_connections=8, pool_maxsize=16, max_retries=0)
        s.mount("http://", ad); s.mount("https://", ad)
    except Exception: pass
    if proxy: s.proxies = proxy_dict(proxy)
    if len(cache) >= 4:
        old_key = next(iter(cache))
        try: cache.pop(old_key).close()
        except Exception: pass
    cache[proxy] = s
    return s

def oauth_post(s, path, headers, data, proxy=None):
    global WORKING_OAUTH
    with NET_LOCK: hosts = [WORKING_OAUTH] if WORKING_OAUTH else OAUTH_HOSTS
    candidates = hosts + [x for x in OAUTH_HOSTS if x not in hosts]
    last_r = None
    had_exc = False
    for base in candidates:
        b = base.rstrip("/")
        host_key = b.replace("https://", "").replace("http://", "").split("/")[0]
        _wait_host(host_key); sem = _sem_for(host_key)
        with sem:
            h = dict(headers)
            h["Host"] = host_key
            h["User-Agent"] = h.get("User-Agent", "") + f" {random.randint(1000,9999)}"
            try:
                r = s.post(b + path, headers=h, data=data, timeout=(3.0, 5.5), verify=False)
                if r.status_code == 200:
                    with NET_LOCK: WORKING_OAUTH = base
                    mark_proxy_ok(proxy)
                    return r
                if r.status_code in (429, 403):
                    last_r = r; _mark_cooldown(host_key, mult=1.0); mark_proxy_fail(proxy); continue
                if r.status_code >= 500:
                    last_r = r; _mark_cooldown(host_key, mult=0.5); continue
            except Exception:
                had_exc = True
                continue
    if last_r is not None: return last_r
    if had_exc:
        mark_proxy_fail(proxy)
        raise RuntimeError("OAuth timeout")
    raise RuntimeError("OAuth timeout")

def register_and_grant(s, region, name, password, proxy=None):
    global _REG_LAST_SUCCESS
    reg = str(region or "BD").upper()
    ip_reg = LOGIN_REGION_OVERRIDES.get(reg, reg)
    lang = _lang_for(ip_reg); client_ip = region_ip(ip_reg)
    _register_gate(proxy)
    dev_model, dev_os, _, _ = random.choice(DEVICE_POOL)
    reg_payload = json.dumps({"app_id": 100067, "client_type": 2, "password": password, "source": 2}, separators=(",", ":"))
    h = {
        "Connection": "Keep-Alive", "Accept": "application/json",
        "Accept-Encoding": "gzip", "Content-Type": "application/json; charset=utf-8",
        "User-Agent": f"GarenaMSDK/4.0.44({dev_model} ;{dev_os};{lang};{ip_reg};app {APP_VERSION} {CLIENT_VERSION_CODE};)",
        "Cookie": random.choice(COOKIE_POOL),
        "Authorization": f"Signature {_sign_body(reg_payload)}",
    }
    apply_ip(h, client_ip)
    r = oauth_post(s, "/api/v2/oauth/guest:register", h, reg_payload, proxy=proxy)
    if r.status_code == 429: _register_429_hit(proxy); raise RuntimeError("429-reg")
    if r.status_code == 403: _register_429_hit(proxy); raise RuntimeError("reg-403")
    if r.status_code != 200: raise RuntimeError(f"reg-{r.status_code}")
    j = r.json()
    if j.get("code") != 0:
        if "429" in str(j) or "rate" in str(j).lower(): _register_429_hit(proxy)
        raise RuntimeError(f"reg-code-{j.get('code')}")
    _register_429_clear(proxy); _REG_LAST_SUCCESS = time.time()
    uid = str(j["data"]["uid"])

    hx = "0123456789abcdef"
    device_id = ("02-" + "".join(random.choice(hx) for _ in range(8)) + "-" +
                 "".join(random.choice(hx) for _ in range(4)) + "-" +
                 "".join(random.choice(hx) for _ in range(4)) + "-" +
                 "".join(random.choice(hx) for _ in range(4)) + "-" +
                 "".join(random.choice(hx) for _ in range(12)))
    tok_payload = json.dumps({
        "client_id": 100067, "client_secret": CLIENT_SECRET, "client_type": 2,
        "device_id": device_id, "password": password, "response_type": "token", "uid": int(uid)
    }, separators=(",", ":"))
    th = dict(h)
    th["Authorization"] = f"Signature {_sign_body(tok_payload)}"
    th["Cookie"] = random.choice(COOKIE_POOL)
    apply_ip(th, region_ip(ip_reg))
    r = oauth_post(s, "/api/v2/oauth/guest/token:grant", th, tok_payload, proxy=proxy)
    if r.status_code == 429: _register_429_hit(proxy); raise RuntimeError("429-tok")
    if r.status_code == 403: _register_429_hit(proxy); raise RuntimeError("tok-403")
    if r.status_code != 200: raise RuntimeError(f"tok-{r.status_code}")
    j = r.json()
    if j.get("code") != 0: raise RuntimeError(f"tok-code-{j.get('code')}")
    at = j["data"]["access_token"]; oid = j["data"]["open_id"]
    return uid, device_id, at, oid, client_ip, ip_reg

def major_register(s, region, acc, proxy=None):
    reg = str(region or "BD").upper()
    ip_reg = LOGIN_REGION_OVERRIDES.get(reg, reg)
    lang = _lang_for(ip_reg); client_ip = acc.get("client_ip") or region_ip(ip_reg)
    bases = []
    for b in _region_login_bases(ip_reg):
        if b.rstrip("/") not in bases: bases.append(b.rstrip("/"))
    proto = build_proto({
        1: acc["name"], 2: acc["access_token"], 3: acc["open_id"], 4: acc["device_id"],
        5: 102000007, 6: 4, 7: 1, 9: "guest", 13: 1, 14: xor_open_id(acc["open_id"]),
        15: lang, 16: 1, 22: FIELD_22,
    })
    enc_proto = enc(proto)
    last_err = "MR-failed"
    for mbase in bases:
        host_key = mbase.split("//",1)[-1].split("/",1)[0]
        mh = {
            "User-Agent": UNITY_UA, "Accept": "*/*", "Accept-Encoding": "deflate, gzip",
            "Host": host_key, "X-GA-SV": str(int(time.time())),
            "Authorization": f"Bearer {acc['access_token']}", "X-GA": "v1 1",
            "ReleaseVersion": RELEASE_TAG, "Content-Type": "application/octet-stream",
            "X-Unity-Version": UNITY_VERSION,
        }
        apply_ip(mh, client_ip)
        _wait_host(host_key); sem = _sem_for(host_key)
        with sem:
            try: r = s.post(f"{mbase}/MajorRegister", headers=mh, data=enc_proto, timeout=(3.0,5.5), verify=False)
            except Exception as e:
                last_err = f"MR-err[{host_key}]:{str(e)[:60]}"; continue
        if r.status_code == 429:
            _mark_cooldown(host_key, mult=1.0); mark_proxy_fail(proxy); last_err = f"429-MR[{host_key}]"; continue
        if r.status_code >= 500:
            _mark_cooldown(host_key, mult=0.6); last_err = f"MR-{r.status_code}[{host_key}]"; continue
        if r.status_code != 200:
            last_err = f"MR-{r.status_code}[{host_key}]"; continue
        dec = decode_response_proto(r.content) or {}
        acc_id = None; assigned = acc["name"]
        if isinstance(dec, dict):
            if dec.get(3) and str(dec.get(3)).isdigit(): acc_id = str(dec[3])
            if isinstance(dec.get(9), str) and dec.get(9): assigned = dec[9]
        if not acc_id:
            last_err = f"MR-no-id[{host_key}]"; continue
        acc["account_id"] = acc_id; acc["name"] = assigned; acc["mbase"] = mbase
        return acc
    raise RuntimeError(last_err)

def _post_choose_region(s, jwt, alias, client_ip, base):
    cbase = base.rstrip("/")
    host_key = cbase.split("//",1)[-1].split("/",1)[0]
    body = enc(build_proto({1: alias}))
    h = {
        "Host": host_key, "User-Agent": UNITY_UA, "Connection": "Keep-Alive",
        "Accept": "*/*", "Accept-Encoding": "deflate, gzip",
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": f"Bearer {jwt}", "X-Unity-Version": UNITY_VERSION,
        "X-GA": "v1 1", "X-GA-SV": str(int(time.time())), "ReleaseVersion": RELEASE_TAG,
    }
    apply_ip(h, client_ip)
    try:
        r = s.post(f"{cbase}/ChooseRegion", data=body, headers=h, timeout=(2.2,3.6), verify=False)
        return r.status_code == 200
    except Exception: return False

def _region_aliases(reg):
    if reg in ("IND","IN"): return ["IND","IN"]
    a = _CHOOSE_ALIASES.get(reg, reg)
    return list(dict.fromkeys([a, reg]))

def choose_region(s, region, acc, proxy=None):
    reg = str(region or "BD").upper()
    aliases = _region_aliases(reg)
    client_ip = acc.get("client_ip") or region_ip(reg)
    bases = list(dict.fromkeys([acc["mbase"].rstrip("/")] + [b.rstrip("/") for b in _region_login_bases(reg)]))
    host_key = acc["mbase"].split("//",1)[-1].split("/",1)[0]
    _wait_host(host_key); sem = _sem_for(host_key)
    with sem:
        try:
            nc_body = enc(build_proto({1: int(acc["account_id"]), 2: 1, 3: 3}))
            h = {
                "Host": host_key, "User-Agent": UNITY_UA, "Accept": "*/*",
                "Content-Type": "application/x-www-form-urlencoded",
                "Authorization": f"Bearer {acc['access_token']}",
                "X-Unity-Version": UNITY_VERSION, "X-GA": "v1 1",
                "X-GA-SV": str(int(time.time())), "ReleaseVersion": RELEASE_TAG,
            }
            apply_ip(h, client_ip)
            s.post(f"{acc['mbase']}/ChooseNewbieChoice", headers=h, data=nc_body, timeout=(2.2,3.6), verify=False)
        except Exception: pass
    for b in bases:
        for alias in aliases:
            _post_choose_region(s, acc["access_token"], alias, client_ip, b)

def build_profile_payload(profile, acc, lang, region, client_ip, login_data=False):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    reg = str(region or "BD").upper()
    if profile == "max_profile":
        fields = {
            3: now, 4: "free fire", 5: 1, 7: "2.133.21",
            8: "Android OS 10 / API-29 (QP1A.190711.020/1617006012)",
            9: "Handheld", 10: "Vi India", 11: "WIFI", 12: 1600, 13: 720, 14: "320",
            15: "ARM64 FP ASIMD AES | 2301 | 8", 16: 2799,
            17: "PowerVR Rogue GE8320", 18: "OpenGL ES 3.2 build 1.11@5425693",
            19: f"Google|{uuid.uuid4()}", 20: client_ip or "27.59.76.116",
            21: lang or "en", 22: str(acc["open_id"]), 23: "4", 24: "Handheld",
            25: "realme RMX2189", 26: reg, 29: str(acc["access_token"]), 30: 1,
            41: "Vi India", 42: "WIFI", 57: "1ac4b80ecf0478a44203bf8fac6120f5",
            60: 19799, 61: 398, 62: 5056, 64: 630, 65: 19999, 66: 398, 67: 19799, 73: 1,
            74: "/data/app/com.dts.freefiremax-wM_nCGkPxQvCg13Ysj9JlQ==/lib/arm64", 76: 2,
            77: "38f4751a330688ab124c2c804cec90a5|/data/app/com.dts.freefiremax-wM_nCGkPxQvCg13Ysj9JlQ==/base.apk",
            78: 2, 79: 2, 81: "64", 83: "2019118527", 85: 3, 86: "OpenGLES3", 87: 3071, 88: 4,
            92: 26920, 93: "android_max",
            94: "KqsHT6NSaJMIoBpF19ueWylT2LLilQWlyDB5nQyQ2jsLu3lEd8JXKTxMx65YpoRiQkxpKiSBnUtmwpxCc5vDg6wfBGbnRWlykj7m2+kr9/ErkBD9",
            95: 111207, 96: '{"cur_rate":null,"support_etc2":true}', 97: 1,
            99: "0" if login_data else "4", 100: "4", 104: 13135, 105: 1,
            106: "https://dl-tata.freefireind.in/live/ABHotUpdates/|https://core-tata.freefireind.in/live/ABHotUpdates/|b6756df94c9ff39b46f783f0998378a7",
            107: "1.ba9dc3de1bf701c3",
        }
        if login_data: fields[90] = "New Delhi"; fields[91] = "DL"
        return enc(build_proto(fields))
    if profile == "v3_th":
        fields = {
            3: now, 4: "free fire", 5: 1, 7: "1.132.21",
            8: "Android OS 10 / API-29 (QKQ1.190910.002/V12.5.3.0.QFGMIXM)",
            9: "Handheld", 10: "Banglalink", 11: "WIFI", 12: 1625, 13: 750, 14: "480",
            15: "ARM64 FP ASIMD AES | 2208 | 8", 16: 3736,
            17: "Adreno (TM) 512",
            18: "OpenGL ES 3.2 V@415.0 (GIT@389f9e1, I4b4012dc33, 1605186217) (Date:11/12/20)",
            19: acc["device_id"], 20: client_ip or "103.123.168.247", 21: "en", 22: str(acc["open_id"]),
            23: "4", 24: "Handheld", 25: "Xiaomi Redmi Note 7", 26: reg, 29: str(acc["access_token"]),
            30: 1, 41: "Banglalink", 42: "WIFI", 57: "7428b253defc164018c604a1ebbfebdf",
            60: 51013, 61: 5607, 62: 3471, 63: 10, 64: 5751, 65: 51013, 66: 5751, 67: 51013, 73: 2,
            74: "/data/app/com.dts.freefireth-nEgDZj5QvYYPnCotpnFl8A==/lib/arm64", 76: 1,
            77: "2005116b63d621a3d42d55a46afff998|/data/app/com.dts.freefireth-nEgDZj5QvYYPnCotpnFl8A==/base.apk",
            78: 3, 79: 2, 81: "64", 83: "2019121489", 86: "OpenGLES2", 87: 3071, 88: 4, 92: 8643,
            93: "android",
            94: "KqsHT0ON/tZL2/nZlhh0IpPba+i/fp/yRzmQMPDHXf3mvkLFBQrsme6WHtOLXga9MRCt7wXdiOEuyfWvj0kHjjpmth0=",
            95: 1111107, 96: '{"cur_rate":null,"support_etc2":false}', 97: 1, 98: 1,
            99: "0" if login_data else "4", 100: "4", 102: bytes.fromhex("165d4d15560a0f0537"),
            104: 2910, 105: 1,
            106: "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|6a424c8e961f5b2ca2bb70259b5a2685",
            107: "1.d730388340c30660", 108: FIELD_108,
        }
        if login_data: fields[90] = "Oran"; fields[91] = "31"; fields[103] = 1
        return enc(build_proto(fields))
    if profile == "v2_th":
        fields = {
            3: now, 4: "free fire", 5: 1, 7: "1.135.2",
            8: "Android OS 9 / API-28 (PQ3A.190605.07291804/3793265)",
            9: "Handheld", 10: "Grameenphone", 11: "WIFI", 12: 1334, 13: 750, 14: "240",
            15: "x86-64 SSE3 SSE4.1 SSE4.2 AVX | 2865 | 6", 16: 3003,
            17: "Adreno (TM) 750", 18: "OpenGL ES 3.1 v1", 19: f"Google|{uuid.uuid4()}",
            20: client_ip or "127.0.0.1", 21: "en", 22: str(acc["open_id"]), 23: "4", 24: "Handheld",
            25: "Honor PGT-AN10", 26: reg, 29: str(acc["access_token"]), 30: 1, 41: "Grameenphone",
            42: "WIFI", 57: "7428b253defc164018c604a1ebbfebdf", 60: 52692, 61: 47931, 62: 2519,
            63: 726, 64: 24262, 65: 28234, 66: 50255, 67: 52692, 73: 2,
            74: "/data/app/com.dts.freefireth-VPWGe-4P0G_LGL5yj69Irw==/lib/arm64", 76: 1,
            77: "2005116b63d621a3d42d55a46afff998|/data/app/com.dts.freefireth-VPWGe-4P0G_LGL5yj69Irw==/base.apk",
            78: 3, 79: 2, 81: "64", 83: "2019121489", 85: 3, 86: "OpenGLES2", 87: 4095, 88: 4,
            92: 14785, 93: "android",
            94: "KqsHTxvCCrOkHI486SLJ8ykx7WNQBWhjELz2pcN2nc5mjG3DjK/bqKDt/GtxSvHwh9k2rre5VTnCP7gQoNJI3xwWxy4=",
            95: 1111107, 96: '{"cur_rate":[60,45,30],"support_etc2":false}', 97: 1, 98: 1,
            99: "0" if login_data else "4", 100: "4",
            102: b"D\x01B\x15\x02ZYT\x19P^A_UC_\x11<\n\x03[\\\f)]_\"X\x04Ya\b\x046",
            104: 9164, 105: 1,
            106: "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|6a424c8e961f5b2ca2bb70259b5a2685",
            107: "1.ca0297f5195a4bdf", 108: FIELD_108,
        }
        if login_data: fields[90] = "Oran"; fields[91] = "31"; fields[103] = 1
        return enc(build_proto(fields))
    return None

def _parse_majorlogin_body(body):
    if not body or len(body) < 20: raise RuntimeError("MajorLogin empty body")
    token = None; parsed = None
    candidates = [_aes_decrypt(body, AES_KEY, AES_IV), _aes_decrypt(body, DEFAULT_AES_KEY, DEFAULT_AES_IV)]
    if len(body) > 64: candidates.append(body[64:])
    candidates.append(body)
    for off in (48, 32, 16, 8):
        if len(body) > off: candidates.append(body[off:])
    for buf in candidates:
        if not buf: continue
        p = _parse_proto_try(buf)
        if isinstance(p, dict):
            cand = p.get(8)
            if isinstance(cand, str) and cand.startswith("eyJ") and cand.count(".") == 2:
                token = cand; parsed = p; break
    if not token:
        m = re.search(rb"eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+", body)
        if not m: raise RuntimeError("MajorLogin: no JWT")
        token = m.group(0).decode("utf-8", errors="ignore")
    try:
        pb = token.split(".")[1]; pad_ = "=" * (4 - len(pb) % 4)
        dj = json.loads(base64.urlsafe_b64decode(pb + pad_))
    except Exception: raise RuntimeError("JWT decode failed")
    acc_id = dj.get("account_id") or dj.get("external_id") or dj.get("uid")
    if not acc_id: raise RuntimeError("MajorLogin: no account_id")
    lock = str(dj.get("lock_region") or dj.get("noti_region") or "")
    server_url = ""; server_time = int(time.time())
    if isinstance(parsed, dict):
        u = parsed.get(10)
        if isinstance(u, str) and u: server_url = u
        st = parsed.get(21)
        if st and str(st).isdigit(): server_time = int(st)
    return {"account_id": str(acc_id), "lock_region": lock, "jwt": token,
            "server_url": server_url, "server_time": server_time}

def _post_majorlogin(s, acc, lang, region, client_ip, proxy=None, preferred_mbase=None):
    reg = str(region or "BD").upper()
    login_reg = LOGIN_REGION_OVERRIDES.get(reg, reg)
    login_lang = _lang_for(login_reg) if login_reg != reg else lang
    grp = region_group(reg)
    with _PROFILE_LOCK: cached = _WORKING_LOGIN_PROFILE.get(grp)
    default_order = ["max_profile","v3_th","v2_th"] if grp == "IND" else ["v3_th","v2_th","max_profile"]
    order = ([cached] + [p for p in default_order if p != cached]) if cached in default_order else default_order
    servers = []
    for s_url in [preferred_mbase] + _region_login_bases(reg):
        if s_url and s_url.rstrip("/") not in servers: servers.append(s_url.rstrip("/"))
    last_err = "MajorLogin failed"
    for mbase in servers:
        host_key = mbase.split("//",1)[-1].split("/",1)[0]
        _wait_host(host_key); sem = _sem_for(host_key)
        with sem:
            for prof in order:
                body = build_profile_payload(prof, acc, login_lang, login_reg, client_ip, False)
                if not body: continue
                mh = {
                    "User-Agent": UNITY_UA, "Accept": "*/*", "Accept-Encoding": "deflate, gzip",
                    "Host": host_key, "X-GA-SV": str(int(time.time())),
                    "Authorization": f"Bearer {acc['access_token']}", "X-GA": "v1 1",
                    "ReleaseVersion": RELEASE_TAG,
                    "Content-Type": "application/x-www-form-urlencoded",
                    "X-Unity-Version": UNITY_VERSION,
                }
                apply_ip(mh, client_ip)
                try: r = s.post(f"{mbase}/MajorLogin", headers=mh, data=body, timeout=(3.0,5.5), verify=False)
                except Exception as e:
                    last_err = f"ML[{prof}@{host_key}] exc:{str(e)[:50]}"; continue
                if r.status_code == 200:
                    try:
                        info = _parse_majorlogin_body(r.content)
                        with _PROFILE_LOCK: _WORKING_LOGIN_PROFILE[grp] = prof
                        info["mbase"] = mbase; info["profile"] = prof
                        return info
                    except Exception as e:
                        last_err = f"ML[{prof}] parse:{str(e)[:30]}"; continue
                if r.status_code == 429:
                    _mark_cooldown(host_key, mult=1.0); mark_proxy_fail(proxy); last_err = f"ML-429[{prof}@{host_key}]"; continue
                if r.status_code >= 500: _mark_cooldown(host_key, mult=0.6)
                last_err = f"ML-{r.status_code}[{prof}@{host_key}]"
    raise RuntimeError(last_err)

def _post_choose_region_after_login(s, jwt, region, client_ip, mbase, proxy=None):
    reg = str(region or "BD").upper()
    aliases = _region_aliases(reg)
    bases = list(dict.fromkeys([mbase.rstrip("/")] + [b.rstrip("/") for b in _region_login_bases(reg)]))
    ok = False
    for b in bases:
        for alias in aliases:
            if _post_choose_region(s, jwt, alias, client_ip, b): ok = True
    return ok

def _post_getlogindata(jwt, acc, lang, region, profile, client_ip=None, server_url=None, proxy=None):
    reg = str(region or "BD").upper()
    login_reg = LOGIN_REGION_OVERRIDES.get(reg, reg)
    login_lang = _lang_for(login_reg) if login_reg != reg else lang
    bases = []
    for cand in ([_clean_base_url(server_url or "")] + [b.rstrip("/") for b in _region_client_bases(reg)]):
        if cand and cand not in bases: bases.append(cand)
    body = build_profile_payload(profile, acc, login_lang, login_reg,
                                 client_ip or region_ip(login_reg), login_data=True) \
        or build_profile_payload("v3_th", acc, login_lang, login_reg,
                                 client_ip or region_ip(login_reg), login_data=True)
    s = new_session(proxy); last_err = "GetLoginData failed"
    try:
        for cbase in bases:
            host_key = cbase.replace("https://", "").replace("http://", "").split("/")[0]
            _wait_host(host_key); sem = _sem_for(host_key)
            with sem:
                gh = {
                    "Host": host_key, "User-Agent": EQUIP_UA, "Accept": "*/*",
                    "Accept-Encoding": "deflate, gzip", "Authorization": f"Bearer {jwt}",
                    "X-GA": "v1 1", "X-GA-SV": str(int(time.time())),
                    "ReleaseVersion": RELEASE_TAG, "Content-Type": "application/octet-stream",
                    "X-Unity-Version": EQUIP_UNITY_VERSION,
                }
                apply_ip(gh, client_ip or region_ip(login_reg))
                try: r = s.post(f"{cbase}/GetLoginData", headers=gh, data=body, timeout=(3.0,5.5), verify=False)
                except Exception as e: last_err = f"GLD[{host_key}] exc:{str(e)[:40]}"; continue
                if r.status_code == 200 and len(r.content) >= 20:
                    dec = decode_response_proto(r.content) or {}
                    return {"ok": True, "base_used": cbase, "size": len(r.content),
                            "account_id": str(dec.get(1)) if dec.get(1) else None,
                            "nickname": str(dec.get(4)) if dec.get(4) else None,
                            "level": int(dec.get(6)) if str(dec.get(6,"")).isdigit() else 2,
                            "exp": int(dec.get(7)) if str(dec.get(7,"")).isdigit() else 48}
                last_err = f"GLD[{host_key}] HTTP {r.status_code}"
        raise RuntimeError(last_err)
    finally:
        pass

class GarenaClient:
    def __init__(self, client_ip=None, proxy=None):
        self.session = new_session(proxy); self.client_ip = client_ip
    def _candidate_bases(self, server_url, region="BD"):
        bases = []
        for cand in ([_clean_base_url(server_url or "")] + [b.rstrip("/") for b in _region_client_bases(region)]):
            if cand and cand not in bases: bases.append(cand)
        return bases
    def client_call(self, endpoint, payload, jwt, server_url):
        base = _clean_base_url(server_url)
        if not base: return 0, b""
        path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
        url = f"{base}{path}"
        host = base.replace("https://", "").replace("http://", "").split("/")[0]
        h = {"Host": host, "User-Agent": EQUIP_UA, "Accept": "*/*",
             "Accept-Encoding": "deflate, gzip", "Authorization": f"Bearer {jwt}",
             "X-GA": "v1 1", "X-GA-SV": str(int(time.time())), "ReleaseVersion": RELEASE_TAG,
             "Content-Type": "application/x-www-form-urlencoded",
             "X-Unity-Version": EQUIP_UNITY_VERSION}
        apply_ip(h, self.client_ip)
        try:
            r = self.session.post(url, headers=h, data=payload, verify=False, timeout=(3.0,5.5))
            return r.status_code, r.content
        except Exception: return 0, b""
    def post_endpoint(self, endpoint, fields, jwt, server_url, region="BD", retries=2):
        if not jwt: return False, None, 0, b""
        path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
        body = enc(build_proto(fields)); last_status = 0; last_raw = b""
        for base in self._candidate_bases(server_url, region):
            for attempt in range(1, retries + 1):
                st, raw = self.client_call(path, body, jwt, base)
                last_status, last_raw = st, raw
                if st == 200: return True, decode_response_proto(raw), st, raw
                if attempt < retries: time.sleep(0.08 * attempt)
        return False, None, last_status, last_raw
    def change_bio(self, jwt, server_url, region="BD", bio_text=None):
        target = bio_text if bio_text is not None else BIO_TEXT
        attempts = [target, "TEAM VDC", "VDC", "Free Fire"]
        for text in attempts:
            fields = {5: "", 6: "", 8: str(text), 9: 1, 11: "", 12: "", 16: ""}
            ok, _d, _s, _r = self.post_endpoint("/UpdateSocialBasicInfo", fields, jwt, server_url, region=region)
            if ok: return True, str(text)
        return False, ""

def bio_worker_loop():
    while not STATE["stop"].is_set():
        try: client_url, jwt, bio, proxy, region = BIO_QUEUE.get(timeout=0.5)
        except queue.Empty: continue
        try:
            gc = GarenaClient(proxy=proxy)
            try:
                ok, _txt = gc.change_bio(jwt, client_url, region=region, bio_text=bio)
                if ok:
                    with STATE["lock"]: STATE["bio_ok"] += 1
            finally:
                pass
        except Exception: pass
        finally: BIO_QUEUE.task_done()

def _lock_ok(lock, reg):
    if not lock: return False
    lock = lock.upper(); reg = str(reg or "").upper()
    want = _CHOOSE_ALIASES.get(reg, reg).upper()
    return lock in (reg, want) or (reg in ("IND","IN") and lock == "IND")

def generate_one(region, proxy=None):
    reg = str(region or "BD").upper()
    lang = _lang_for(reg)
    s = new_session(proxy)
    try:
        name = generate_random_name("SILENT")
        password = generate_64hex_password()
        uid, device_id, at, oid, client_ip, ip_reg = register_and_grant(s, reg, name, password, proxy=proxy)
        acc = {"uid": uid, "password": password, "access_token": at, "open_id": oid,
               "device_id": device_id, "name": name, "region": reg, "client_ip": client_ip}
        acc = major_register(s, reg, acc, proxy=proxy)
        choose_region(s, reg, acc, proxy=proxy)
        ml_info = _post_majorlogin(s, acc, lang, reg, client_ip, proxy=proxy, preferred_mbase=acc["mbase"])
        acc["account_id"] = ml_info["account_id"] or acc["account_id"]
        acc["token"] = ml_info["jwt"]
        acc["lock_region"] = ml_info["lock_region"] or reg
        acc["mbase"] = ml_info["mbase"]
        acc["profile_used"] = ml_info["profile"]
        acc["server_url"] = ml_info.get("server_url") or region_client(reg)
        if not _lock_ok(acc.get("lock_region"), reg):
            try:
                if _post_choose_region_after_login(s, acc["token"], reg, client_ip, acc["mbase"], proxy=proxy):
                    ml_info2 = _post_majorlogin(s, acc, lang, reg, client_ip, proxy=proxy, preferred_mbase=acc["mbase"])
                    acc["account_id"] = ml_info2["account_id"] or acc["account_id"]
                    acc["token"] = ml_info2["jwt"]
                    acc["lock_region"] = ml_info2["lock_region"] or acc["lock_region"]
            except Exception: pass
        try:
            ld = _post_getlogindata(acc["token"], acc, lang, reg, acc["profile_used"],
                                    client_ip=client_ip, server_url=acc.get("server_url"), proxy=proxy)
            if ld.get("base_used"): acc["server_url"] = ld["base_used"]
            if ld.get("account_id"): acc["account_id"] = ld["account_id"]
            if ld.get("nickname"): acc["name"] = ld["nickname"]
            acc["level"] = ld.get("level", 2); acc["exp"] = ld.get("exp", 48)
        except Exception:
            acc["level"] = 2; acc["exp"] = 48
        acc["release_version"] = RELEASE_TAG
        acc["client_version"] = CLIENT_VERSION
        acc["bio"] = BIO_TEXT
        acc["cached_at"] = int(datetime.now().timestamp())
        acc["created_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return acc
    finally:
        pass

def load(p, d):
    if not os.path.exists(p): return d
    try: return json.load(open(p, "r", encoding="utf-8"))
    except: return d

def save(p, d):
    t = p + ".tmp"; json.dump(d, open(t, "w", encoding="utf-8"), indent=2, ensure_ascii=False); os.replace(t, p)

def normalize_region(raw):
    r = str(raw or "BD").strip().upper()
    if r in REGIONS: return [r]
    if r == "ALL": return list(REGIONS.keys())
    for k in REGIONS:
        if k in r: return [k]
    return ["BD"]

# ═══════════════════════════════════════════════════════════════════
# WEB LAYER
# ═══════════════════════════════════════════════════════════════════
from flask import Flask, request, jsonify
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "vdc-web-secret")
sock = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

_WORKERS = []
_RUN_LOCK = threading.Lock()
_RUNNING = False


def _push_log(line):
    STATE["logs"].append(line)
    if len(STATE["logs"]) > 200:
        STATE["logs"] = STATE["logs"][-200:]
    sock.emit("log", {"line": line, "ok": STATE["ok"], "total": STATE["total"],
                      "speed": round(STATE["speed"], 2), "active": STATE["active"],
                      "bio_ok": STATE["bio_ok"], "retries": STATE["retries"]})


@app.route("/")
def index():
    return PAGE


@app.route("/api/regions")
def api_regions():
    return jsonify(list(REGIONS.keys()))


@app.route("/api/status")
def api_status():
    return jsonify({"running": _RUNNING, "ok": STATE["ok"], "total": STATE["total"],
                    "speed": STATE["speed"], "active": STATE["active"],
                    "bio_ok": STATE["bio_ok"], "retries": STATE["retries"]})


@app.route("/api/accounts")
def api_accounts():
    return jsonify(STATE["accounts"][-100:])


def _runner(regions, count, workers):
    global _RUNNING
    try:
        load_proxies()
        n_prox = len([p for p in PROXIES if p])
        if n_prox:
            WORKERS = max(1, min(workers, min(120, max(12, n_prox * 3))))
        else:
            WORKERS = max(1, min(workers, 6))
        unlimited = count <= 0
        target = 0 if unlimited else len(regions) * count
        STATE.update({"ok": 0, "retries": 0, "total": target, "region": regions[0],
                      "worker_count": WORKERS, "active": WORKERS, "speed": 0.0,
                      "bio_ok": 0, "start_time": time.time(), "last_progress": time.time(),
                      "stop": threading.Event(), "logs": []})
        STATE["accounts"] = load(ACCOUNTS_FILE, [])
        STATE["cache"] = load(TOKEN_CACHE_FILE, {})
        _push_log(f"[start] regions={regions} count={count} workers={WORKERS} proxies={n_prox}")

        bio_workers = max(4, min(24, WORKERS // 3 + 1))
        for _ in range(bio_workers):
            threading.Thread(target=bio_worker_loop, daemon=True).start()

        rc = [0]; rlock = threading.Lock()
        def next_region():
            with rlock:
                r = regions[rc[0] % len(regions)]; rc[0] += 1; return r

        def worker():
            sticky = None; uses = 0
            while not STATE["stop"].is_set():
                with STATE["lock"]:
                    if not unlimited and STATE["ok"] >= target: return
                region = next_region()
                t0 = time.time(); acc = None; err = ""; proxy = None
                for attempt in range(4):
                    if STATE["stop"].is_set(): return
                    if sticky is None or uses >= 5:
                        sticky = get_proxy(); uses = 0
                    proxy = sticky; uses += 1
                    try:
                        acc = generate_one(region, proxy=proxy)
                        mark_proxy_ok(proxy)
                        break
                    except Exception as e:
                        err = str(e)
                        mark_proxy_fail(proxy)
                        sticky = None
                        if proxy is None and ("429" in err or "403" in err):
                            time.sleep(1.5 + random.uniform(0.5, 2.0))
                if acc is None:
                    with STATE["lock"]:
                        STATE["retries"] += 1; STATE["last_progress"] = time.time()
                    _push_log(f"retry [{region}] ({err[:60]})")
                    continue
                dt = time.time() - t0
                with STATE["lock"]:
                    STATE["accounts"].append(acc); STATE["cache"][acc["uid"]] = acc
                    STATE["ok"] += 1; STATE["last_progress"] = time.time()
                    idx = STATE["ok"]; elapsed = max(1, time.time() - STATE["start_time"])
                    STATE["speed"] = idx / elapsed
                _push_log(f"OK #{idx} [{region}] {acc['name']} id={acc['account_id']} lock={acc.get('lock_region','?')} {dt:.1f}s")
                BIO_QUEUE.put((acc["server_url"], acc["token"], BIO_TEXT, proxy, region))

        _WORKERS.clear()
        for i in range(WORKERS):
            def _dw(delay=min(2.0, i * 0.05)):
                time.sleep(delay); worker()
            t = threading.Thread(target=_dw, daemon=True); _WORKERS.append(t); t.start()

        def watchdog():
            while not STATE["stop"].is_set():
                time.sleep(10.0)
                with STATE["lock"]: since = time.time() - STATE["last_progress"]
                if since > 45.0:
                    _push_log(f"watchdog: no progress {since:.0f}s — resetting")
                    with _GATE_LOCK:
                        for st in _GATE_STATE.values():
                            st["pause"] = 0.0; st["streak"] = 0; st["tokens"] = 1.5
                    with PROXY_LOCK:
                        for st in PROXY_STATE.values():
                            st["fails"] = 0; st["cooldown"] = 0.0
                    with STATE["lock"]: STATE["last_progress"] = time.time()
        threading.Thread(target=watchdog, daemon=True).start()

        def saver():
            while not STATE["stop"].is_set():
                time.sleep(2.0)
                with STATE["lock"]:
                    ac = list(STATE["accounts"]); ca = dict(STATE["cache"])
                if ac:
                    try: save(ACCOUNTS_FILE, ac)
                    except: pass
                if ca:
                    try: save(TOKEN_CACHE_FILE, ca)
                    except: pass
        threading.Thread(target=saver, daemon=True).start()

        while not STATE["stop"].is_set():
            with STATE["lock"]:
                done = (not unlimited and STATE["ok"] >= target)
                active = sum(1 for t in _WORKERS if t.is_alive())
                STATE["active"] = active
            sock.emit("stats", {"ok": STATE["ok"], "total": STATE["total"],
                                "speed": round(STATE["speed"], 2), "active": active,
                                "bio_ok": STATE["bio_ok"], "retries": STATE["retries"]})
            if done or active == 0: break
            time.sleep(0.5)
        STATE["stop"].set()
        for t in _WORKERS: t.join(timeout=0.5)
        save(ACCOUNTS_FILE, STATE["accounts"]); save(TOKEN_CACHE_FILE, STATE["cache"])
        _push_log(f"done — generated={STATE['ok']} retries={STATE['retries']} bio={STATE['bio_ok']}")
        sock.emit("done", {"ok": STATE["ok"], "retries": STATE["retries"], "bio_ok": STATE["bio_ok"]})
    finally:
        with _RUN_LOCK:
            _RUNNING = False


@sock.on("start")
def on_start(data):
    global _RUNNING
    with _RUN_LOCK:
        if _RUNNING:
            emit("log", {"line": "already running"})
            return
        _RUNNING = True
    regions = normalize_region(data.get("region", "BD"))
    count = int(data.get("count", 500) or 0)
    workers = int(data.get("workers", 8) or 8)
    threading.Thread(target=_runner, args=(regions, count, workers), daemon=True).start()


@sock.on("stop")
def on_stop():
    STATE["stop"].set()
    emit("log", {"line": "stop requested"})


PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TEAM VDC — Generator</title>
<script src="https://cdn.socket.io/4.7.5/socket.io.min.js"></script>
<style>
:root{--bg:#0b0f14;--panel:#121821;--line:#1f2a37;--txt:#f0f4f8;--mut:#7a869a;
--grn:#00E676;--blu:#00BBF9;--yel:#FEE440;--pnk:#F15BB5;--pur:#9B5DE5}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--txt);font-family:"JetBrains Mono",Consolas,monospace;font-size:14px}
header{padding:14px 20px;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:12px;flex-wrap:wrap}
header h1{font-size:16px;margin:0;letter-spacing:1px}
.pill{padding:3px 10px;border-radius:999px;font-size:11px;border:1px solid var(--line);color:var(--mut)}
.pill.live{border-color:var(--grn);color:var(--grn)}
.pill.dead{border-color:var(--pnk);color:var(--pnk)}
.grid{display:grid;grid-template-columns:320px 1fr;gap:14px;padding:14px 20px}
@media(max-width:820px){.grid{grid-template-columns:1fr}}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px}
.card h2{font-size:12px;text-transform:uppercase;letter-spacing:1px;color:var(--mut);margin:0 0 10px}
label{display:block;font-size:11px;color:var(--mut);margin:10px 0 4px}
select,input{width:100%;padding:8px 10px;background:#0b0f14;border:1px solid var(--line);
border-radius:6px;color:var(--txt);font-family:inherit;font-size:13px;outline:none}
select:focus,input:focus{border-color:var(--blu)}
.row{display:flex;gap:8px}
.row>*{flex:1}
button{padding:10px;border:none;border-radius:6px;font-family:inherit;font-weight:700;
font-size:13px;cursor:pointer;letter-spacing:.5px}
#start{background:var(--grn);color:#04140a;width:100%;margin-top:14px}
#stop{background:#2a1a1f;color:var(--pnk);width:100%;margin-top:8px}
button:disabled{opacity:.4;cursor:not-allowed}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:10px}
.stat{background:#0b0f14;border:1px solid var(--line);border-radius:8px;padding:8px 10px}
.stat .k{font-size:10px;color:var(--mut);text-transform:uppercase;letter-spacing:1px}
.stat .v{font-size:18px;font-weight:700;margin-top:2px}
#log{height:52vh;overflow-y:auto;background:#070a0e;border:1px solid var(--line);
border-radius:8px;padding:10px;font-size:12px;line-height:1.6;white-space:pre-wrap;word-break:break-word}
#log .ok{color:var(--grn)}#log .retry{color:var(--yel)}#log .sys{color:var(--mut)}
#log .done{color:var(--blu);font-weight:700}
#accs{max-height:200px;overflow-y:auto;font-size:11px;color:var(--mut);
background:#070a0e;border:1px solid var(--line);border-radius:8px;padding:8px;margin-top:10px}
</style></head><body>
<header>
  <h1>✦ TEAM VDC — GENERATOR</h1>
  <span class="pill" id="status-pill">idle</span>
  <span class="pill" id="prox-pill">proxies: —</span>
</header>
<div class="grid">
  <div class="card">
    <h2>Config</h2>
    <label>Region</label>
    <select id="region"><option value="ALL">ALL (rotate)</option></select>
    <div class="row">
      <div><label>How many acc</label><input id="count" type="number" value="500" min="1"></div>
      <div><label>Workers</label><input id="workers" type="number" value="8" min="1" max="120"></div>
    </div>
    <button id="start">▶ START GENERATOR</button>
    <button id="stop" disabled>■ STOP</button>
    <div id="accs"></div>
  </div>
  <div class="card">
    <h2>Live</h2>
    <div class="stats">
      <div class="stat"><div class="k">Generated</div><div class="v" id="s-ok">0</div></div>
      <div class="stat"><div class="k">Retries</div><div class="v" id="s-retries" style="color:var(--yel)">0</div></div>
      <div class="stat"><div class="k">Active</div><div class="v" id="s-active" style="color:var(--blu)">0</div></div>
      <div class="stat"><div class="k">Speed</div><div class="v" id="s-speed" style="color:var(--grn)">0.00/s</div></div>
    </div>
    <div id="log"></div>
  </div>
</div>
<script>
const $=id=>document.getElementById(id);
const sock=io();
let running=false;

fetch("/api/regions").then(r=>r.json()).then(list=>{
  const sel=$("region");
  list.forEach(r=>{const o=document.createElement("option");o.value=r;o.textContent=r;sel.appendChild(o);});
});

function addLog(line, cls){
  const d=document.createElement("div");
  d.className=cls||"sys";
  d.textContent=line;
  const log=$("log"); log.appendChild(d); log.scrollTop=log.scrollHeight;
}
function setStats(d){
  if(d.ok!==undefined)$("s-ok").textContent=d.ok;
  if(d.retries!==undefined)$("s-retries").textContent=d.retries;
  if(d.active!==undefined)$("s-active").textContent=d.active;
  if(d.speed!==undefined)$("s-speed").textContent=d.speed.toFixed(2)+"/s";
}
function setRunning(v){
  running=v;
  $("start").disabled=v; $("stop").disabled=!v;
  $("status-pill").textContent=v?"running":"idle";
  $("status-pill").className="pill "+(v?"live":"");
}

$("start").onclick=()=>{
  if(running)return;
  $("log").innerHTML="";
  setRunning(true);
  sock.emit("start",{
    region:$("region").value,
    count:parseInt($("count").value)||0,
    workers:parseInt($("workers").value)||8
  });
};
$("stop").onclick=()=>{ sock.emit("stop"); };

sock.on("log",d=>{
  let cls="sys";
  if(d.line.startsWith("OK "))cls="ok";
  else if(d.line.startsWith("retry"))cls="retry";
  else if(d.line.startsWith("done"))cls="done";
  addLog(d.line,cls);
  if(d.ok!==undefined)setStats(d);
});
sock.on("stats",setStats);
sock.on("done",d=>{
  setRunning(false);
  addLog(`DONE — generated=${d.ok} retries=${d.retries} bio=${d.bio_ok}`,"done");
  fetch("/api/accounts").then(r=>r.json()).then(list=>{
    $("accs").textContent=list.map(a=>`${a.name} | ${a.account_id} | ${a.lock_region}`).join("\n");
  });
});
sock.on("connect",()=>{
  fetch("/api/status").then(r=>r.json()).then(s=>{
    if(s.running){setRunning(true);addLog("reattached to running session","sys");}
  });
});
</script></body></html>"""


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("VDC_WEB_HOST", "0.0.0.0")
    sock.run(app, host=host, port=port, allow_unsafe_werkzeug=True)