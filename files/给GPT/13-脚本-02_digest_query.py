#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""G3 read-only verification: query Docker Hub registry metadata for python:3.11-alpine (no Docker Engine, no image pull).
Read-only HTTPS metadata only: token -> manifest index -> linux/amd64 manifest -> config blob HEAD redirect.
Saves raw outputs + summary into this evidence dir."""
import datetime, hashlib, json, pathlib, socket, ssl, sys, urllib.parse, urllib.request, urllib.error

EV = pathlib.Path(__file__).resolve().parent
UA = "zcode-g3-readonly-verify"
ACCEPT = ", ".join([
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
])

def now():
    return datetime.datetime.now().astimezone().isoformat()

def get(url, headers=None, redirect=True):
    req = urllib.request.Request(url, headers=dict({"User-Agent": UA}, **(headers or {})))
    if redirect:
        r = urllib.request.urlopen(req, timeout=30)
    else:
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a, **k):
                return None
        op = urllib.request.build_opener(NoRedirect)
        try:
            r = op.open(req, timeout=30)
        except urllib.error.HTTPError as e:
            r = e
    return r

lines = []
def P(s):
    print(s)
    lines.append(s)

P("== G3 read-only verify: python:3.11-alpine digest / platform / registry domains ==")
P("ts=" + now())
P("host_os=Windows (python urllib; no Docker Engine; no image pull)")
P("dns:")
for h in ["auth.docker.io", "registry-1.docker.io", "production.cloudflare.docker.com",
          "dl-cdn.alpinelinux.org", "pypi.org", "files.pythonhosted.org"]:
    try:
        infos = socket.getaddrinfo(h, 443, proto=socket.IPPROTO_TCP)
        ips = sorted({i[4][0] for i in infos})
        P("  %s -> %s" % (h, ", ".join(ips[:4])))
    except Exception as e:
        P("  %s -> ERR %r" % (h, e))

# 1) token
tok_url = "https://auth.docker.io/token?service=registry.docker.io&scope=repository:library/python:pull"
r = get(tok_url)
tj = json.loads(r.read().decode("utf-8"))
tok = tj["token"]
(EV / "02-raw-token-meta.json").write_text(json.dumps({"ts": now(), "url": tok_url,
    "http": getattr(r, "status", None), "token_len": len(tok), "expires_in": tj.get("expires_in")}, ensure_ascii=False, indent=2), encoding="utf-8")
P("")
P("[1] auth.docker.io token OK (http=%s, token_len=%d, expires_in=%s)" % (getattr(r, "status", None), len(tok), tj.get("expires_in")))

AUTH = {"Authorization": "Bearer " + tok, "Accept": ACCEPT}

# 2) manifest index for tag 3.11-alpine
man_url = "https://registry-1.docker.io/v2/library/python/manifests/3.11-alpine"
r = get(man_url, AUTH)
body = r.read()
hdr = dict(r.headers)
hdr_l = {k.lower(): v for k, v in hdr.items()}
idx_digest = hdr_l.get("docker-content-digest", "")
ct = hdr_l.get("content-type", "")
(EV / "02-raw-index.json").write_bytes(body)
P("")
P("[2] GET %s" % man_url)
P("  http=%s" % getattr(r, "status", None))
P("  content-type=%s" % ct)
P("  Docker-Content-Digest=%s" % idx_digest)
P("  body_sha256=%s" % hashlib.sha256(body).hexdigest())
P("  body_bytes=%d" % len(body))
idx = json.loads(body.decode("utf-8"))
mediaType = idx.get("mediaType", "")
mans = idx.get("manifests", [])
P("  mediaType=%s  manifests=%d" % (mediaType, len(mans)))
target = None
plats = []
for m in mans:
    p = m.get("platform", {}) or {}
    plats.append("  - %s/%s%s digest=%s%s" % (
        p.get("os"), p.get("architecture"), ("/" + p["variant"]) if p.get("variant") else "",
        m.get("digest"), " [ATTESTATION]" if (m.get("annotations", {}).get("vnd.docker.reference.type") == "attestation-manifest") else ""))
    if p.get("os") == "linux" and p.get("architecture") == "amd64" and not p.get("variant") and "attestation" not in json.dumps(m.get("annotations", {})):
        target = m
P("  manifests list:")
for x in plats:
    P(x)

if target is None:
    P("ERROR: no linux/amd64 manifest found")
    (EV / "02-digest-python311-alpine.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    sys.exit(1)

amd_digest = target["digest"]
P("")
P("[3] linux/amd64 manifest digest = %s" % amd_digest)
AUTH2 = {"Authorization": "Bearer " + tok, "Accept": ACCEPT}
m_url = "https://registry-1.docker.io/v2/library/python/manifests/" + amd_digest
r = get(m_url, AUTH2)
mb = r.read()
mh = {k.lower(): v for k, v in dict(r.headers).items()}
(EV / "02-raw-manifest-linux-amd64.json").write_bytes(mb)
man = json.loads(mb.decode("utf-8"))
cfg_digest = man.get("config", {}).get("digest", "")
layers = man.get("layers", [])
P("  http=%s  content-type=%s" % (getattr(r, "status", None), mh.get("content-type", "")))
P("  Docker-Content-Digest=%s" % mh.get("docker-content-digest", ""))
P("  mediaType=%s" % man.get("mediaType", ""))
P("  config.digest=%s (size=%s)" % (cfg_digest, man.get("config", {}).get("size")))
P("  layers=%d  total_compressed_size=%d" % (len(layers), sum(l.get("size", 0) for l in layers)))
for i, l in enumerate(layers):
    P("    layer[%d] digest=%s size=%d" % (i, l.get("digest"), l.get("size", 0)))

# 4) config blob HEAD (no redirect follow) to observe registry->CDN Location
c_url = "https://registry-1.docker.io/v2/library/python/blobs/" + cfg_digest
r = get(c_url, {"Authorization": "Bearer " + tok}, redirect=False)
ch = {k.lower(): v for k, v in dict(r.headers).items()}
P("")
P("[4] blob HEAD %s (no redirect follow)" % c_url)
P("  http=%s" % getattr(r, "status", getattr(r, "code", "")))
P("  content-type=%s  content-length=%s" % (ch.get("content-type", ""), ch.get("content-length", "")))
P("  location=%s" % ch.get("location", "(none)"))
loc = ch.get("location", "")
if loc:
    P("  location_host=%s" % urllib.parse.urlparse(loc).netloc)

# 5) cross-check via hub.docker.com tag API
try:
    hub_url = "https://hub.docker.com/v2/repositories/library/python/tags/3.11-alpine"
    r = get(hub_url)
    hb = r.read()
    (EV / "02-raw-hub-tag-api.json").write_bytes(hb)
    hj = json.loads(hb.decode("utf-8"))
    P("")
    P("[5] cross-check hub.docker.com tag API http=%s digest=%s" % (getattr(r, "status", None), hj.get("digest")))
    for im in hj.get("images", [])[:8]:
        if im.get("architecture") == "amd64":
            P("  hub images[amd64]: digest=%s os=%s arch=%s variant=%s size=%s status=%s" % (
                im.get("digest"), im.get("os"), im.get("architecture"), im.get("variant"), im.get("size"), im.get("status")))
except Exception as e:
    P("hub api cross-check ERR %r" % (e,))

# 6) reachability probes of Alpine / PyPI endpoints (HEAD, read-only metadata)
P("")
P("[6] related source host reachability (HEAD, read-only)")
for u in ["https://dl-cdn.alpinelinux.org/alpine/latest-stable/main/x86_64/APKINDEX.tar.gz",
          "https://pypi.org/simple/flask/", "https://files.pythonhosted.org/"]:
    try:
        req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": UA})
        try:
            rr = urllib.request.urlopen(req, timeout=30)
            P("  HEAD %s -> http=%s" % (u, rr.status))
        except urllib.error.HTTPError as e:
            P("  HEAD %s -> http=%s" % (u, e.code))
    except Exception as e:
        P("  HEAD %s -> ERR %r" % (u, e))

P("")
P("== SUMMARY ==")
P("python:3.11-alpine index digest (multi-arch) = %s" % idx_digest)
P("python:3.11-alpine linux/amd64 manifest digest = %s" % amd_digest)
P("python:3.11-alpine linux/amd64 config digest = %s" % cfg_digest)
P("Pinned Dockerfile form: FROM python:3.11-alpine@sha256:<linux/amd64 manifest digest>  (or index digest for multi-arch)"
  if False else "Pinned Dockerfile form (amd64): FROM python:3.11-alpine@sha256:%s" % amd_digest.split(":", 1)[-1])

(EV / "02-digest-python311-alpine.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
