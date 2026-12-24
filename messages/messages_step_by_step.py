"""Read the LinkedIn inbox and dry-run a reply through the API.

Nothing is sent: every send uses "send": False.
Run: GOLOGIN_TOKEN=... python messages_step_by_step.py
"""
import os
import requests

API = "https://ai.gologin.com/accounts-api"
HEADERS = {"Authorization": f"Bearer {os.environ['GOLOGIN_TOKEN']}"}


def get(path, **params):
    r = requests.get(f"{API}{path}", headers=HEADERS, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def mask(value):  # keep screenshots free of names and ids
    return value[:4] + "..." if value else value


# Step 1: list the connected accounts
accounts = get("/accounts")
account = next(a for a in accounts if a["status"] == "active")
print(f"1. Accounts: {len(accounts)} connected, using {mask(account['id'])} "
      f"(status {account['status']}, IP country {account['proxyCountry']})")

# Step 2: check today's message budget before doing anything
account_limits = get(f"/accounts/{account['id']}/limits")
limits = {l["key"]: l for l in account_limits["limits"]}
msg = limits["messages_per_day"]
print(f"2. Limits: stage {account_limits['stage']}, "
      f"messages today {msg['used']}/{msg['effective']}, "
      f"InMail per day {limits['inmail_per_day']['effective']}")

# Step 3: unread counts across every account in the workspace
unread = get(f"/workspaces/{account['workspaceId']}/inbox/unread")
print(f"3. Unread: {unread['total']} across {len(unread['byAccount'])} accounts")

# Step 4: read the newest conversation from the stored inbox
convs = get(f"/workspaces/{account['workspaceId']}/conversations")["conversations"]
conv = convs[0]
thread = get(f"/conversations/{conv['id']}/messages")["messages"]
print(f"4. Conversation with [name hidden]: {len(thread)} message(s), "
      f"unread={conv['unread']}")

# Step 5: dry-run a reply in that conversation (send stays False)
reply = requests.post(
    f"{API}/linkedin/messages/send",
    headers=HEADERS,
    json={
        "accountId": account["id"],
        "conversationId": conv["external"]["threadId"],
        "message": "Thanks, I will take a look next week.",
        "send": False,
    },
    timeout=120,
).json()
print(f"5. Reply dry run: status={reply['status']}, reason={reply.get('reason')}, "
      f"chars={reply['message_chars']}")

# Step 6: the budget is untouched after a dry run
after = {l["key"]: l for l in get(f"/accounts/{account['id']}/limits")["limits"]}
print(f"6. Messages today after the dry run: {after['messages_per_day']['used']}"
      f"/{after['messages_per_day']['effective']}")
