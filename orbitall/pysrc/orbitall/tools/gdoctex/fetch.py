"""Read a Google Doc, and its images, through the Docs API."""

import io
import os
import re
import urllib.parse

from orbitall.tools.gdoctex.convert import GdocError, preview_image_ids, warn

SCOPES = ["https://www.googleapis.com/auth/documents.readonly"]
API = "https://docs.googleapis.com/v1/documents/"


def parse_doc_ref(ref):
    """Return (document id, tab id or None) from a URL or bare id."""
    m = re.search(r"/document/d/([\w-]+)", ref)
    if not m:
        return ref, None
    query = urllib.parse.urlparse(ref).query
    return m.group(1), (urllib.parse.parse_qs(query).get("tab") or [None])[0]


def session(creds_path, scopes=SCOPES):
    """A session that signs its requests with the credentials in `creds_path`."""
    try:
        import google.auth
        from google.auth.transport.requests import AuthorizedSession
    except ImportError:
        raise GdocError(
            "google-auth and requests are not installed; they are in environment.yml"
        ) from None
    if not creds_path or not os.path.isfile(os.path.expanduser(creds_path)):
        raise GdocError(
            f"credentials file not found: {creds_path!r} "
            "(pass --creds or set GOOGLE_APPLICATION_CREDENTIALS)"
        )
    creds, _ = google.auth.load_credentials_from_file(
        os.path.expanduser(creds_path), scopes=scopes
    )
    return AuthorizedSession(creds)


def api(sess, method, url, access="Viewer is enough", **kwargs):
    """Call the Docs API and return its JSON. `access` is the access the call
    needs, for the hint when it is refused."""
    resp = sess.request(method, url, timeout=120, **kwargs)
    if resp.status_code != 200:
        try:
            detail = resp.json()["error"]["message"]
        except Exception:
            detail = resp.text[:200]
        who = getattr(sess.credentials, "service_account_email", None)
        hint = ""
        if resp.status_code in (403, 404):
            hint = (
                "\n  Share the doc with "
                f"{who or 'the account these credentials belong to'} "
                f"({access}) and check the Google Docs API is "
                "enabled in its project."
            )
        raise GdocError(f"Docs API returned {resp.status_code}: {detail}{hint}")
    return resp.json()


def fetch_doc(doc_id, creds_path, suggestions=None, sess=None):
    """The Docs API's JSON for a doc, with every tab's content. `suggestions`
    is a suggestionsViewMode, such as SUGGESTIONS_INLINE."""
    params = {"includeTabsContent": "true"}
    if suggestions:
        params["suggestionsViewMode"] = suggestions
    return api(sess or session(creds_path), "GET", API + doc_id, params=params)


def download_images(tab, figdir, link_dir):
    """Download a tab's inline images into `figdir`. Returns
    {inlineObjectId: the image's path from `link_dir`}, for \\includegraphics."""
    import requests

    out = {}
    objects = tab.get("inlineObjects", {})
    previews = preview_image_ids(tab)
    for n, (obj_id, obj) in enumerate(sorted(objects.items()), 1):
        if obj_id in previews:
            continue
        emb = obj.get("inlineObjectProperties", {}).get("embeddedObject", {})
        uri = emb.get("imageProperties", {}).get("contentUri")
        if not uri:
            continue
        try:
            resp = requests.get(uri, timeout=60)
            resp.raise_for_status()
        except Exception as exc:
            warn(f"could not download image {n}: {exc}")
            continue
        ctype = resp.headers.get("content-type", "").split(";")[0]
        ext = {"image/png": "png", "image/jpeg": "jpg"}.get(ctype)
        data = resp.content
        if not ext:  # pdfLaTeX only takes PNG, JPEG and PDF
            try:
                from PIL import Image

                png = io.BytesIO()
                Image.open(io.BytesIO(data)).save(png, format="PNG")
            except Exception:
                warn(
                    f"image {n} is {ctype or 'an unknown type'} and could "
                    "not be converted to PNG; left out"
                )
                continue
            data, ext = png.getvalue(), "png"
        figdir.mkdir(parents=True, exist_ok=True)
        path = figdir / f"img-{n:02d}.{ext}"
        path.write_bytes(data)
        out[obj_id] = path.relative_to(link_dir).as_posix()
    return out
