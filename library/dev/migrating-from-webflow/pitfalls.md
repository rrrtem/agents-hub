# Pitfalls of a Webflow migration, and their fixes

Each line cost real time on the Polotno migration (December 2026).

## Webflow

- **API limit: 150 requests a minute.** Pace at most 40 a minute, one at a time; pause a full minute when 10 or fewer remain. Snapshot and image cache must resume after an interruption.
- **`/items` vs `/items/live`.** Live values are what visitors see. An item with unpublished edits: publish the live values and save the edits as a draft on top. Archived items: skip and report.
- **Items deleted in Webflow.** The import fails and names them; it never withdraws them quietly. A stale snapshot must not empty the site.
- **Snapshot age.** Refuse a snapshot older than 24 hours; refresh it on switch day (`--refresh`).
- **Rich text is the hardest part.** Spike on the 5 hardest posts first. Some facts exist only in the rendered page (effective image widths): read them from saved live pages.
- **Some images have no `srcset` on live,** which changes card heights. Read it from saved pages.
- **List settings** (sort, filters, limit 100, items hidden with class `hide`) live in the Designer, not the API. Copy them, limits included.
- **Slugs:** non-ASCII slugs, duplicates, and slugs equal to Webflow ids all need handling.
- **Form submissions** hold personal data: read them only during the final import, straight into the database; never print, log, save or commit them.

## Payload 4

- `overrideAccess` defaults to `false` in the Local API. Public queries never pass `true`; import and seed always do.
- `readVersions` inherits `read`, so public read exposes old and draft versions. Restrict it on every public collection.
- Versions and authorship are on by default; default query depth is 1 (set `depth` explicitly); `config.bin` is gone (use `cli.commands`); `imageSizes` became `variants` in `sharpTransformer`; storage adapters go under `storage`.
- **Every WebP is re-encoded on upload** (treated as animated): 54 of 179 images were shown recompressed. Show `original` unless an editor changed the image.
- **"1:1" checks must compare file bytes, not ids.** Id comparison missed the WebP case.
- A referenced upload is not checked for existence: the import refuses a missing image.
- **The Lexical editor dropped text it did not know** (auto-links, internal links, unknown nodes). Test editing and saving in the admin, not only rendering.
- Blob adapter (beta.12): public stores only; `clientUploads: true` for files over 4.5 MB (the function body limit).
- File names got a `-1` suffix in production because the local media folder already had them. Cosmetic.
- Password hashing does not use `PAYLOAD_SECRET`.
- No e-mail adapter: password-reset mail goes to the log.

## Vercel

- **Two Vercel logins on one Mac.** Run every command through a wrapper with its own config folder that refuses unless `whoami` is the site's account (`scripts/vc`). The personal login stays untouched.
- **`vercel link`, `env pull` and `blob create-store` overwrite `.env.local`** of the folder they run in. Run them from a separate folder.
- **`use-node-version` in `.npmrc` is refused** by the build. Pin Node with `useNodeVersion` in `pnpm-workspace.yaml`.
- **Pin `engines.node`** in `package.json` **and `regions`** in `vercel.json`, or Vercel picks Node 26 and Washington.
- **Secrets are write-only.** `vercel env run` gives `PAYLOAD_SECRET` empty; command-line tasks use a one-off value.
- **`vercel curl` silently creates a protection-bypass key** on the project. Only with the owner's yes; revoke it afterwards.
- **Standard Protection** covers generated deployment addresses, but production domains may be public. Use `--prod --skip-domain` until switch day.
- **Hobby:** runtime logs kept about 1 hour; Blob 1 GB storage, 10 GB transfer, 2,000 uploads a month; Neon free 1 GB. At 1–3 MB of images per page view, 10 GB is about 5,000–10,000 views a month.
- Migrations run in the Vercel build, on the unpooled address, only when a `DATABASE_ROLE` setting equals `VERCEL_ENV`.
- A commit author who is not a team member was accepted for CLI deploys.
- Vercel answers malformed paths such as `/post/%00` with its own 400.

## This Mac and parallel sessions

- **macOS bash 3.2:** no `timeout` command; heredocs inside `$(...)` break.
- **iCloud folder:** set `com.apple.fileprovider.ignore#P` on `node_modules` and `.next` (`scripts/setup`); symlinked `*.nosync` folders fail because pnpm deletes the target.
- **Several sessions in one checkout:** stage files by explicit path; never run the test suite in two sessions at once (shared test database); run final checks in a separate git worktree.
- **Secrets** are typed by the owner in their own terminal (`scripts/set-env`, `gh secret set`). Never read or print a value or the database address.
