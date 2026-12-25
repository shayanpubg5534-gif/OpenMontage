# Where finished media is kept: recommendation for Episode 007 onward

Written December 25, 2026. A recommendation: nothing was bought, moved, deleted or signed up for. Prices are from web searches on that
day; the providers' own pages could not be opened from the production machine, so check them before paying.

## The situation

- `openmontage-renders` holds 103 GB. GitHub accepts pushes and answers each with "Repository is approaching its size quota". It
  does not say what the quota is. GitHub recommends repositories under 5 GB and at most 10 GB on disk, and limits one push to 2 GB.
- Episode 006 accounts for almost all of it, because four complete films were kept: the pieces and films of Dec 21 (26 GB), Dec 23 to 24 (44 GB),
  Dec 25 morning (19 GB), the correction (3.3 GB), Section A and the previews (13 GB). One film with everything needed to rebuild it is about 30 GB.
- This correction added 3.3 GB. Rendering and exporting the whole film again, as the passes before did, added 19 to 44 GB.
- Risk: when GitHub refuses a push, the newest work is the work without a backup. Everything stored so far
  can still be read: the files of this correction were downloaded again and matched.

## What was compared

| | Cost for 105 GB | Cost for 500 GB | Reliability and recovery | On an Android phone |
|---|---|---|---|---|
| GitHub repository (now) | 0 | not possible | versioned, verified by our manifest; undocumented limit, files cut into 90 MB parts | poor: files must be joined on a computer |
| GitHub Git LFS | about $6.65 a month (10 GB free, then $0.07 per GB), downloads billed after 10 GB a month | about $34 | as above, files up to 2 GB | poor |
| Backblaze B2 | about $0.70 a month ($6.95 per TB, first 10 GB free) | about $3.50 | a storage service made for this: whole files, versions, Object Lock against deletion; downloads free up to three times what is stored | fair: a download link opens in the browser |
| Cloudflare R2 | about $1.45 a month ($0.015 per GB, a rise reported for January 2027) | about $7.50 | comparable, downloads always free | fair |
| Google Drive, 2 TB plan | about $9.99 a month | the same | single files up to 5 TB; easy to delete by mistake, no protection of the kind Object Lock gives | best: the film is one tap from the YouTube app |

## Recommendation

1. **Code, scripts, notes, manifests and standards stay in GitHub.** They are small and it is the right place for them.
2. **Finished media of Episode 007 onward goes to one Backblaze B2 bucket** with Object Lock: about $1 a month for several episodes. The existing
   manifest, checksums and restore check stay as they are; `scripts/vault.py` needs a second place to write to, tested with
   a small file before anything depends on it.
3. **Everything already stored stays where it is**, untouched, as the archive of Episodes 005 and 006.
4. **If the free space of your Google account allows it, or you already pay for a larger plan, Google Drive is the easiest hand-over** of the
   one file you upload to YouTube: 2 GB per episode, no joining of parts. It would be a delivery place, not the backup.
5. **Fewer whole films.** Corrections with `scripts/replace_span.py`, native rendering only after the preview is approved, and one
   export of each kind bring an episode to about 30 to 40 GB.

Two copies in two companies would be safer than one. For the final film, its mix and captions (about 3 GB an episode) that costs next to
nothing: they could go to both B2 and GitHub.

## What it needs from the producer, if approved

- A Backblaze account with a payment card, a private bucket, and a key limited to that bucket, entered through the secure key form and never
  in the chat; and permission for this environment to reach the bucket's address.
- A decision before the first render of Episode 007. Until then nothing changes, and the correction of Episode 006 is stored completely.

## What is not known

- How much room GitHub leaves before it refuses a push.
- Your Google account's free space and plan.
- Current list prices, beyond what the searches returned.

Sources: [GitHub, about large files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github),
[GitHub, repository limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits),
[GitHub, Git LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs),
[Backblaze B2 pricing](https://www.backblaze.com/cloud-storage/pricing), [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing/),
[report on the R2 price rise](https://www.networkworld.com/article/4259084/cloudflare-raises-r2-storage-rates-by-23-putting-cloud-budgets-under-pressure.html),
[Google plans](https://one.google.com/about/plans), [Google Drive file sizes](https://support.google.com/drive/answer/37603).
