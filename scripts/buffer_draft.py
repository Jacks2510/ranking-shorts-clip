#!/usr/bin/env python3
"""Save a YouTube Short as a Buffer DRAFT using your own Buffer API key (Buffer GraphQL API).

The key is read from the BUFFER_API_KEY environment variable. It is never stored in this repo or the vault.

usage:
  python scripts/buffer_draft.py channels
  python scripts/buffer_draft.py draft --channel <channelId> --video-url <public mp4 url> --title "..." [--thumb-url <jpg url>]
  python scripts/buffer_draft.py schema      # lists the API's mutations (to find the media upload one if URLs are refused)

Defaults follow the channel rules: draft only, Comedy (23), public, not for kids,
notifySubscribers false, isAiGenerated false.
"""
import argparse, json, os, ssl, sys, urllib.request, urllib.error
import certifi  # Python's own CA store here rejects Buffer's Let's Encrypt chain; certifi's is current

API = "https://api.buffer.com"


def gql(query, variables=None):
    key = os.environ.get("BUFFER_API_KEY")
    if not key:
        sys.exit("BUFFER_API_KEY is not set. Set it in your own terminal first (see the instructions).")
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(API, data=body, headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req, timeout=120, context=ssl.create_default_context(cafile=certifi.where())) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:1500]}")


def channels():
    orgs = gql("query { account { organizations { id name } } }")
    print(json.dumps(orgs, indent=1))
    for o in orgs.get("data", {}).get("account", {}).get("organizations", []):
        res = gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id service name } }", {"o": o["id"]})
        print(json.dumps(res, indent=1))


def schema():
    res = gql("query { __schema { mutationType { fields { name args { name type { name kind ofType { name } } } } } } }")
    for f in res.get("data", {}).get("__schema", {}).get("mutationType", {}).get("fields", []):
        print(f["name"], [a["name"] for a in f["args"]])
    if "errors" in res:
        print(json.dumps(res["errors"], indent=1))


def draft(a):
    video = {"url": a.video_url}
    if a.thumb_url:
        video["thumbnailUrl"] = a.thumb_url
    q = """
    mutation($input: CreatePostInput!) {
      createPost(input: $input) {
        ... on PostActionSuccess { post { id status } }
        ... on MutationError { message }
      }
    }"""
    inp = {
        "channelId": a.channel,
        "text": a.text or a.title,
        "schedulingType": "automatic",
        "mode": "addToQueue",
        "saveToDraft": not a.due_at,  # draft unless --due-at is given
        "assets": [{"video": video}],
        "metadata": {"youtube": {
            "type": "short", "title": a.title, "categoryId": "23", "privacy": "public",
            "madeForKids": False, "notifySubscribers": False, "isAiGenerated": False,
        }},
    }
    if a.tiktok:  # TikTok channel: no YouTube fields; AI label always off (user rule)
        inp["metadata"] = {"tiktok": {"isAiGenerated": False}}
    if a.due_at:  # scheduled for an exact time, e.g. 2026-12-12T10:00:00-05:00 (user rule: 10 AM ET slot)
        inp["mode"] = "customScheduled"
        inp["dueAt"] = a.due_at
    print(json.dumps(gql(q, {"input": inp}), indent=1))


p = argparse.ArgumentParser()
sub = p.add_subparsers(dest="cmd", required=True)
sub.add_parser("channels")
sub.add_parser("schema")
d = sub.add_parser("draft")
d.add_argument("--channel", required=True)
d.add_argument("--video-url", required=True)
d.add_argument("--title", required=True)
d.add_argument("--text")
d.add_argument("--thumb-url")
d.add_argument("--tiktok", action="store_true", help="TikTok channel (no YouTube metadata)")
d.add_argument("--due-at", help="schedule instead of draft: ISO time with offset")
a = p.parse_args()
{"channels": channels, "schema": schema, "draft": lambda: draft(a)}[a.cmd]()
