# Phase 7C: network access and National Archives API setup

Status: proposal for approval, 2026-12-12. Nothing in the environment has been changed, no key has been requested, and nothing has been downloaded for Phase 7C.

Network access for the "OpenMontage" cloud environment stays at **Limited**. Unrestricted access is not requested. Nothing is purchased, no rate limit is bypassed, and no bot or JavaScript challenge is worked around.

## What is already allowed

| host | used for | status |
|---|---|---|
| archive.org | Internet Archive search (`advancedsearch.php`), item metadata (`/metadata/<id>`), download links | allowed, works |
| www.loc.gov | Library of Congress item and collection JSON, including each item's rights advisory | allowed, works |
| tile.loc.gov | Library of Congress master files (TIFF and, for film, video files) | allowed, works |
| catalog.archives.gov | National Archives Catalog and its API v2 | allowed; down for maintenance until Monday, December 14, 8 am ET (checked today: it serves a maintenance page) |

## Minimum additions requested

| # | host | why it is needed | how it would be added |
|---|---|---|---|
| 1 | Internet Archive data servers, one exact host per approved item (for example `dn801204.us.archive.org`) | `archive.org/download/<item>/<file>` answers with a redirect to the server that holds that item. For "Better Housing News Flashes (No. 7)" (1935) it was `dn801204.us.archive.org`. The item's metadata (`server`, `d1`, `d2`) names the host before any download. | I request each exact host on an approval card, only after that item's rights, date and provenance pass verification. Usually one host per item. |
| 2 | hdl.loc.gov | Library of Congress collection rights pages now redirect to the handle server. Examples: the Carol M. Highsmith rights page (`/rr/print/res/482_high.html` → `hdl.loc.gov/loc.pnp/res.482.high`) and the John Margolies page (`/rr/print/res/723_marg.html`). The Phase 7B register records both as unread. | One approval card. |
| 3 | The National Archives object-file host, exact name confirmed from the first API response | The API returns each digital object's address in `digitalObjects[].objectUrl`. NARA's documentation and scripts do not name the host, and the API is down until Monday, so I cannot read it yet. NARA publishes bulk data through Amazon's open-data registry, so the host is probably an Amazon S3 address. | After the first keyed search, I request the exact host that appears in `objectUrl`, on an approval card. |
| 4 | National Archives API key for catalog.archives.gov | Search and record access through API v2, including each record's own "Use Restrictions" field, which the Phase 7B register could not read for the two DOCUMERICA photographs. | Stored as a network secret through the secure form. It does not add a host, because catalog.archives.gov is already allowed. |

### Internet Archive: two ways to allow the data servers

I recommend per-item exact hosts. It is the narrowest grant, and each host is tied to an item that has already passed verification. The cost is one approval card per item, or per batch of items if several are approved together.

The alternative is a single wildcard, `*.us.archive.org`, which covers every Internet Archive data server. My environment tool refuses wildcards, so you would add it yourself: open the cloud environment menu in the session's title bar, choose Edit, and under Network access (Limited) add it to Allowed domains, leaving "Allow package managers" ticked. It is broader, and it saves cards if the shortlist grows. Steps: https://code.claude.com/docs/en/cloud-environments#network-access

### Library of Congress: a caveat on rights pages

Some Library of Congress pages answer automated requests with a Cloudflare "Just a moment… Enable JavaScript" page or a 403. That is bot protection, separate from the allowlist, and I will not try to get past it. Allowing hdl.loc.gov may also lead to a further redirect to another loc.gov host; if so, I will name that exact host before asking for it.

If a rights page is still blocked after that, I will record it as unread in the asset register and rely on the item-level rights advisory, with the gap stated. You could also open the page in your own browser and paste its rights text into the chat. It is public text, so pasting it is safe.

### National Archives object host: a caveat

If `objectUrl` uses the shared address `s3.amazonaws.com` with a bucket path, allowing that host would open every bucket reachable that way, which is broader than the National Archives alone. I will tell you which form the URLs take before requesting it, and I will prefer a bucket-specific host name if the API offers one.

## National Archives API key: how to obtain it

1. Send an email to `Catalog_API@nara.gov` from an address you choose. Give your name and the email address you want associated with the key, and ask for a read-only key for the Catalog API v2. A read-only key does not need a Catalog account. NARA's documentation mentions no fee.
2. NARA replies with the key. Do not paste it into this chat, a file, a commit or a message to me.
3. Tell me in chat that the key has arrived. I will open the secure form for host `catalog.archives.gov`, header `x-api-key`, with no prefix. You enter the key in the form, and the environment's network proxy adds it to requests to that host. I never see the value, and it is not stored in an environment variable, the code, either repository or the chat.
4. Or add it yourself: cloud environment menu in the session's title bar, then Edit, then Network secrets (shown as "API credentials" in apps that have not updated). Host `catalog.archives.gov`, header `x-api-key`, value: the key.

The key applies to your personal "OpenMontage" environment, so your other sessions on that environment can use it too. You can delete it from Network secrets at any time.

### Limits I will keep to

- NARA allows 10,000 queries per month per key. Going over blocks the key until the first of the next month, so I will keep a running count and stop at 2,000 for this phase. Keys unused for 12 months are deactivated.
- The Catalog and API are unavailable until Monday, December 14, 8 am ET.
- Internet Archive and loc.gov requests are paced (about one per second), and I stop on any 429 or Retry-After.

## Not requested

- Unrestricted network access.
- Wikimedia Commons stays allowed but is no longer needed for National Archives images once the API works. That lets us take NARA's own file and read NARA's own use-restriction field in place of the Commons copy. Commons asks automated clients for contact details, and I will not send yours.
- The stock hosts (pixabay.com, cdn.pixabay.com, api.pexels.com, images.pexels.com) stay as they are. STANDARD §3G already forbids stock in Epoch Ledger episodes, `source_assets.py` refuses stock entries, and other OpenMontage pipelines may use those hosts, so removing them would change the existing production pipeline. If you prefer a hard block for this channel, I can propose their removal on a card.

## What happens after approval

1. I search the Internet Archive and the Library of Congress, and the National Archives once its API is back, for authentic film and photographs: suburban development, working Americans, home construction, mortgage lending and the housing market, across 1970 to 2025 and the earlier periods the narration refers to.
2. Each candidate is verified on its own record: date, creator or sponsor, place, archive identifier, verbatim rights statement, and its link to a specific narration passage (STANDARD §3G and §3H). A collection's general status is never treated as an item's permission. Of the 14 Prelinger housing items found so far, only one carries a public-domain mark on its record, which shows why every item must be checked.
3. Only items that pass are downloaded, and only then do I ask for the data-server host. Files go to the private renders repository, never to OpenMontage.
4. Revised test renders begin only after you approve the concepts in `CONCEPTS.md`.
