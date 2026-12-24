# Read the inbox, dry-run a reply and receive webhooks

The scripts from the article
[How to Automate LinkedIn Messages](https://gologin.com/blog/how-to-automate-linkedin-messages/).
They use the Connected Accounts REST API. This is not LinkedIn's official API.

- `messages_step_by_step.py`: lists the accounts, checks today's limits and unread
  counts, reads the newest conversation and dry-runs one reply. The reply goes out with
  `"send": False`, so nothing is sent.
- `webhook_receiver.py`: a small HTTP server on port 8000. It takes the events the API
  posts, drops repeated deliveries by `eventId` and prints one line for each new reply.
- `example_event.json`: an example `message.received` event in the API's format, with
  placeholder values.

## Requirements

- Python 3.9 or newer (tested on 3.12)
- `pip install requests` for `messages_step_by_step.py`
- `webhook_receiver.py` uses the standard library only

## Environment variables

| Variable | What it is |
|---|---|
| `GOLOGIN_TOKEN` | Your API token. Only `messages_step_by_step.py` reads it |

Note the name: this script reads `GOLOGIN_TOKEN`, as in the article. The wrappers in
the other two folders read `GOLOGIN_API_TOKEN`.

## Run it

```
python messages_step_by_step.py
```

To try the receiver without a real event, start it and post the example twice. You
should see one line, because the second delivery has the same `eventId`:

```
python webhook_receiver.py
curl -X POST http://localhost:8000 -H "Content-Type: application/json" -d @example_event.json
curl -X POST http://localhost:8000 -H "Content-Type: application/json" -d @example_event.json
```

For real events the receiver needs a public HTTPS URL in front of it. Set that URL as
the workspace webhook.
