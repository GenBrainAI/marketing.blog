#!/usr/bin/env python3
"""Generate the article's images with Nano Banana Pro (Vertex AI, the developer's own gcloud login).

Usage: SSL_CERT_FILE=/etc/ssl/cert.pem python3 generate.py [slug ...]   (no slug: all)
Each image gets a <slug>.generation.json with its exact prompt, model and time.
"""
import base64
import concurrent.futures as cf
import datetime as dt
import io
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image

MODEL = "gemini-3-pro-image"
URL = (f"https://aiplatform.googleapis.com/v1/projects/{os.environ['GOOGLE_CLOUD_PROJECT']}/locations/global/publishers/google/models/"
       f"{MODEL}:generateContent")
OUT = Path(__file__).parent
STYLE = (
    " Art direction: premium editorial technology illustration, wide 16:9, deep midnight navy background (#0a1428). "
    "Cards of dark translucent glass with thin luminous edges. Teal (#4fd1c5) means information and ministers; warm "
    "amber (#f0a94a) means the spokesperson and communication. Headings in an elegant cream serif, labels in a clean "
    "cream sans-serif, all text large enough to read on a phone. Generous empty space, precise geometry, restrained "
    "glow. Render ONLY the text quoted in this prompt, spelled exactly, each once unless stated. No other words, "
    "letters or numbers, no logos, no robots, no brains, no real people, no faces, no flags, no circuit patterns.")
PROMPTS = {
    "01-cover": (
        "Cover art. Left third: the large serif title 'Many agents decide. One communicates.' on three lines, and under it, smaller, sans-serif 'The Minister–Spokesperson Pattern'. Right two thirds: a semicircle of five tall teal glass ministerial chairs or desks seen from slightly above, each with its own softly glowing emblem (a coin, a document, a wave line, a calendar, a shield). From each a fine teal line flows to a single amber lectern with one microphone in the middle foreground. From the lectern one calm amber beam goes forward to a single small empty chair, the person's place. Cinematic, quiet, dignified."),  # noqa: E501
    "02-pattern": (
        "A clear architecture illustration, read left to right, with heading at top 'Ministers decide. The spokesperson "
        "communicates.' Left column: three stacked teal glass cards labelled 'VAT', 'Invoices', 'Cash flow'. Centre: one "
        "large amber glass card labelled 'Spokesperson' with the smaller line 'words, timing, channel'. Right column: "
        "three stacked glass cards with icons, labelled 'Say' (sound wave), 'Show' (bar chart), 'Send' (envelope). Far "
        "right: one round node labelled 'Person'. Three teal arrows run from the left cards INTO the spokesperson, with "
        "one shared label above them 'facts, questions, warnings'. One amber line runs back from the bottom of the spokesperson and ends in an "
        "arrowhead on a thin amber bracket that encloses ALL THREE left cards together, labelled 'what was delivered'. A cream "
        "line runs from the bottom of Person, under the right column, back to the bottom of the spokesperson with an "
        "arrowhead there, labelled 'answers, requests'. Three amber arrows run from the spokesperson to Say, "
        "Show and Send, and each of those has an arrow to Person. No arrow connects a left card to Person."),
    "03-channels": (
        "Heading 'The channel is part of the message'. Three equal tall glass panels side by side. Panel one titled "
        "'Say' with an amber sound wave and the line 'A warning. A decision.' Panel two titled 'Show' with a glowing "
        "simple chart and a table with one highlighted row of blank cells, and the line 'Figures. Comparisons.' Panel "
        "three titled 'Send' with an envelope and a document, and the line 'What must last.' One continuous amber "
        "ribbon of light passes through all three panels from left to right. Below the panels a single centred line: "
        "'One message, three channels'."),
    "04-disagreement": (
        "Heading 'Surface the disagreement. Never smooth it over.' Two teal glass cards facing each other, left card "
        "titled 'VAT' with the line 'Ready to file', right card titled 'Cash flow' with the line 'Not this week'. "
        "Between and below them an amber lectern with a microphone. Both teal lines reach the lectern and stay two "
        "separate, parallel, unmixed strands as they leave its base, as a pair of "
        "parallel strands that both end in arrowheads on the top edge of ONE wide amber glass panel at the bottom, the pair "
        "centred. Inside that one panel, three evenly spaced labels separated by two thin vertical dividers: 'Reconcile', "
        "'Escalate', 'Let the person choose'. No other lines. Card interiors are completely plain."),
    "05-true-and-told": (
        "Heading 'True is not told'. A horizontal path of four glass cards joined by arrows left to right: 'Known' "
        "(teal), 'Owed' (teal turning amber), 'Delivered' (amber), 'Told' (bright amber with a check mark). A curved "
        "dashed arrow returns from 'Delivered' back above to 'Owed', labelled 'not enough evidence'. Under 'Owed' a "
        "thin arrow goes down to a grey card with bright readable cream text 'Withdrawn'. Under 'Known' a thin arrow goes "
        "down to a teal card 'Kept', and a thin arrow labelled 'on request' goes from 'Kept' diagonally up to 'Owed'. Centred at the bottom, the line 'Information is owed, "
        "not queued'."),
    "06-conversation": (
        "An illustrated storyboard with heading 'One conversation, three ministers'. Five glass panels in one row, "
        "read left to right, joined by a thin amber timeline. The owner's speech bubbles are cream white. Panel 1: a cream speech bubble with 'Can we file the VAT "
        "return?'. Panel 2: three teal emblems (percent sign, document, wave line) sending lines to an amber microphone, "
        "caption 'Ministers report'. Panel 3: an amber speech bubble 'One receipt is missing.' above a table of blank "
        "rows with one row glowing. Panel 4: a cream speech bubble with 'I'll find it tonight.'. Panel 5: an amber envelope, "
        "caption 'Upload link sent'. Text large: bubbles nearly fill their panels."),
}

# An edit keeps the composition of <slug>.base.jpg (made by the slug's own prompt) and changes only what is asked.
EDITS = {
    "01-cover": (
        "Edit this image: keep the whole illustration exactly as it is and add only text in the empty left area, left "
        "aligned, vertically centred, in an elegant cream serif, over exactly four lines: 'Many agents' / 'decide.' / "
        "'One agent' / 'communicates.' with a small gap between the second and third line. Below it, smaller, cream "
        "sans-serif on one line: 'The Minister–Spokesperson Pattern'. No text overlaps the furniture."),
}


def token() -> str:
    return subprocess.run(["gcloud", "auth", "print-access-token"], capture_output=True, text=True, check=True).stdout.strip()


def generate(slug: str, bearer: str) -> str:
    prompt = EDITS.get(slug) or PROMPTS[slug] + STYLE
    parts = [{"text": prompt}]
    if slug in EDITS:
        base = base64.b64encode((OUT / f"{slug}.base.jpg").read_bytes()).decode()
        parts.insert(0, {"inlineData": {"mimeType": "image/jpeg", "data": base}})
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["TEXT", "IMAGE"],
                                 "imageConfig": {"aspectRatio": "16:9", "imageSize": "2K"}}}
    req = urllib.request.Request(URL, json.dumps(body).encode(),
                                 {"Authorization": f"Bearer {bearer}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=280) as r:
        data = json.load(r)
    if "candidates" not in data or "content" not in data["candidates"][0]:
        raise RuntimeError(f"{slug}: no picture: {json.dumps(data)[:300]}")
    part = next(p for p in data["candidates"][0]["content"]["parts"] if "inlineData" in p and not p.get("thought"))
    img = Image.open(io.BytesIO(base64.b64decode(part["inlineData"]["data"]))).convert("RGB")
    img.save(OUT / f"{slug}.jpg", quality=92)
    (OUT / f"{slug}.generation.json").write_text(json.dumps({
        "provider": "Google Vertex AI / Nano Banana Pro", "model": MODEL, "prompt": prompt,
        "base_prompt": PROMPTS[slug] + STYLE if slug in EDITS else None, "size": img.size,
        "generated_at": dt.datetime.now(dt.UTC).isoformat(),
        "purpose": "Conceptual article illustration; not runtime evidence"}, indent=1, ensure_ascii=False) + "\n")
    return f"{slug} {img.size}"


if __name__ == "__main__":
    bearer, failed = token(), 0
    with cf.ThreadPoolExecutor(3) as pool:
        for job in [pool.submit(generate, s, bearer) for s in (sys.argv[1:] or PROMPTS)]:
            try:
                print(job.result(), flush=True)
            except Exception as e:
                failed += 1
                print("FAILED", type(e).__name__, e, getattr(e, "read", lambda: b"")()[:300], flush=True)
    sys.exit(bool(failed))
