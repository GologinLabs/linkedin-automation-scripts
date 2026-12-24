"""Small wrapper Codex calls to reach LinkedIn through the Connected Accounts API.

Reads and dry runs only: posts and follow-ups always go out with publish/send = False.
The token comes from the GOLOGIN_API_TOKEN environment variable and is never printed.
Standard library only, so the agent has nothing to install.
"""
import json
import os
import sys
import urllib.request

API = "https://ai.gologin.com/accounts-api"
HEADERS = {"Authorization": f"Bearer {os.environ['GOLOGIN_API_TOKEN']}"}
ACCOUNT = os.environ["LI_ACCOUNT_ID"]


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    headers = dict(HEADERS, **({"Content-Type": "application/json"} if data else {}))
    req = urllib.request.Request(API + path, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def mask(value):
    return (value or "")[:4] + "..."


def newest_conversation():
    """Newest stored conversation of this account that has messages."""
    workspace = call("GET", f"/accounts/{ACCOUNT}")["workspaceId"]
    convs = call("GET", f"/workspaces/{workspace}/conversations")["conversations"]
    for conv in convs:
        if conv["accountId"] != ACCOUNT:
            continue
        messages = call("GET", f"/conversations/{conv['id']}/messages")["messages"]
        if messages:
            return conv, messages
    return None, []


def main():
    cmd, *args = sys.argv[1:] or ["help"]
    if cmd == "status":
        a = call("GET", f"/accounts/{ACCOUNT}")
        out = {"account": mask(a.get("id")), "status": a.get("status"),
               "status_reason": a.get("statusReason"), "ip_country": a.get("proxyCountry")}
    elif cmd == "limits":
        lim = call("GET", f"/accounts/{ACCOUNT}/limits")
        out = {"stage": lim["stage"],
               "today": {l["key"]: f'{l["used"]}/{l["effective"]}' for l in lim["limits"]
                         if l["key"].endswith("_per_day") and l["used"] is not None}}
    elif cmd == "post-dry":
        out = call("POST", "/linkedin/posts/create",
                   {"accountId": ACCOUNT, "text": args[0], "publish": False})
    elif cmd == "inbox":
        conv, messages = newest_conversation()
        if not conv:
            out = {"conversation": None}
        else:
            last = messages[-1]
            out = {"conversation": mask(conv["id"]), "unread": conv["unread"],
                   "messages": len(messages),
                   "last_from": "me" if last["fromSelf"] else "them",
                   "last_text": last["text"]}
    elif cmd == "followup-dry":
        conv, _ = newest_conversation()
        r = call("POST", "/linkedin/messages/send",
                 {"accountId": ACCOUNT, "conversationId": conv["external"]["threadId"],
                  "message": args[0], "send": False})
        out = {k: r.get(k) for k in ("status", "reason", "message_chars")}
    else:
        out = {"usage": "li.py status | limits | post-dry <text> | inbox | followup-dry <text>"}
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
