---
name: migrating-from-webflow
description: Use when moving a website off Webflow to a self-hosted stack (Next.js, Payload CMS, Postgres, Vercel or similar), when planning or estimating such a move, preparing accounts and tokens for it, importing Webflow CMS items, images or form submissions, or deploying the rebuilt site before switching DNS. Triggers include "migrate from Webflow", "leave Webflow", "Webflow API import", «перенос с вебфлоу», «переезд с Webflow», «миграция сайта».
---

# Migrating a site from Webflow

## Overview

Rebuild the site 1:1 (design and data), keep every URL and SEO tag, test the new site at its own protected address, and switch DNS last. Most of the time goes into accounts, terms, the network and rich text, not into pages.

Reference build: Polotno (polotno.media), private repo `rrrtem/polotno-website`, in `~/Library/Mobile Documents/com~apple~CloudDocs/B — WIP/POLOTNO WEBSITE`. 78 posts, 28 questions, 179 images, 16 form submissions; Next.js 16 + Payload 4 beta + Neon Postgres + Vercel Blob on Vercel Hobby; two days of sessions in December 2026. Its spec, plan and decision log are in `docs/superpowers/` and `.superpowers/sdd/`.

**Before writing the import or running any Vercel command, read [pitfalls.md](pitfalls.md).**

## Ask the owner for these first, in one message

1. **Hosting account** for the site, signed in, mailbox open for codes, ready to accept the database provider's terms (Neon via the Vercel Marketplace). The owner types passwords, codes and terms.
2. **Webflow API token**, read-only: CMS, Sites, Pages, Assets, Forms. The owner puts it into `.env.local` (`scripts/set-env WEBFLOW_TOKEN`) and revokes it after the switch.
3. **Font licences**; the font files are taken from Webflow into the private repo.
4. **A network where long database sessions work.** Test with about 20 sessions that each send 20 KB to the database. A VPN (Tailscale) stalled half of them.
5. **The freeze date** when editing in Webflow stops. Until then the import runs again and again.
6. **The folder.** `~/Projects` is simplest. In iCloud, `node_modules` and `.next` must be kept out of sync (see pitfalls).
7. **Answers to the decisions below.**

## Decisions for day one

| Question | Polotno's answer | Why it matters |
|---|---|---|
| CMS version | Payload 4 beta, pinned exactly | Betas break between versions; Payload 3 is stable with the same data model |
| Move form submissions? | Yes, with personal data | Straight into the final database at the last import; never a file, log or git |
| Membership pages | Not rebuilt, 404 | Rebuilding means user accounts and logins |
| Static pages editable? | No, in code | One collection and admin less |
| Image hosting | Public Vercel Blob store | Fast, no function per image; the adapter supports public stores only |
| Deploys | GitHub Actions, no GitHub↔Vercel link | Project-scoped token in a GitHub environment only `main` can use |
| Test environment | None: production tested at `*.vercel.app` before DNS | Hobby allows 2,000 Blob uploads a month; one import uses about 4 per image |
| Pixel comparison | No; a separate design session | Saves a day |
| SEO | Every URL, meta, redirect and header as on live; add sitemap, `llms.txt`, Markdown copies, JSON-LD | Search ranking must not drop |
| Analytics | Once, only on the own domain | Production also answers at `*.vercel.app` |
| Admin e-mail | Undecided on Polotno; decide early | Without an adapter, "Forgot password?" sends nothing |

## Order of work

1. **Inventory** with the Webflow tools: collections, pages, list settings, forms. **Save every live page** (HTML and headers) as the reference.
2. **Spec, then plan**; execute test-first.
3. **Snapshot once** (Polotno's whole CMS: 8 API requests) and cache images from the public CDN. Work offline from the copies.
4. **Build locally** and compare every page with its saved live page: status, DOM, head, redirects, headers.
5. **Import locally twice**; the second run changes nothing.
6. **Cloud:** project, Blob store, database, settings; migrate; owner creates the first admin; import; compare production with local item by item.
7. **Staged deploy** (`vercel deploy --prod --skip-domain`): reachable only at its own protected address.
8. **Checks** (below).
9. **GitHub deploys** in mode `staged`; merge to `main`.
10. **Switch day** (below).

## Checks that caught real bugs

1. Every page against its saved live page (Polotno: 324 checks).
2. Import twice → unchanged; production vs local by content hash.
3. Blob listing: main files + variants + originals, none missing or extra, each 200 with the right size and type.
4. As a stranger: users, subscribers and versions refused, no drafts, admin shows sign-in and not the first-user form.
5. Browser, desktop and phone: 0 errors, 0 analytics requests outside the own domain.
6. After 3 and 7 idle minutes: pages still answer (a paused database wakes in about 2 s).
7. 390 px wide: no page wider than the screen.

## Switch day

1. Freeze Webflow editing.
2. Final import with `--refresh --with-submissions`; compare counts with Webflow.
3. Add the domain to the hosting project; set `VERCEL_DEPLOY=live`; deploy.
4. Change DNS; watch analytics Realtime.
5. Keep Webflow paid and unchanged for 30 days: rollback is a DNS change.
6. Revoke the Webflow token.

## Reusable files in the Polotno repo

| File | What it does |
|---|---|
| `scripts/vc` | Vercel CLI with its own login folder; refuses the wrong account |
| `scripts/on-production` | One command against the production database and store, from a separate folder |
| `scripts/set-env`, `scripts/create-user` | Owner types a secret or the first admin password unseen |
| `scripts/vercel-build` | Migrate, then build, on Vercel |
| `scripts/setup` | Install and keep build folders out of iCloud |
| `.github/workflows/deploy.yml` (+ `tests/unit/deploy-workflow.test.ts`) | Tests, browser checks, deploy in mode `staged` or `live` |
| `src/webflow/` | Paced client, snapshot, image cache, saved live pages, import command |
| `src/richtext/`, `src/webflow/richtext.ts` | Webflow HTML → Lexical, and rendering |
| `src/lib/analytics.ts` | Analytics only on the own domain |
| `tests/fidelity/` | Page, list, rich-text and SEO comparison with saved live pages |
