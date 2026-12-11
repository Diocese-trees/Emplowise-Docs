# Backups and restore

Every pass that edits more than a handful of files starts with a cold backup of
both repositories. The backup is a copy of both repos at their pre-change
state, so any pass can be undone without relying on memory or on the remote.

Backup sets live **outside** this repository, under
`/data/backups/<YYYYMMDD>-<label>/`, and are never committed: they are git
history, not source, and committing them would double the repo. This file is
the index of those sets and the instructions for using them.

## Layout of a set

| Item | What it is |
| --- | --- |
| `<repo>.bundle` | Complete history of the repo, all branches and tags, in one file |
| `<repo>.git` | Bare mirror of the same history, ready to clone from |
| `working-tree.diff` | Only when a set is taken mid-pass: the uncommitted rewrite, as a patch |
| `BACKUP.md` | Manifest for that set: sizes, verified HEADs, what changed after it |

A set is only considered good once `git bundle verify` reports "The bundle
records a complete history" for every bundle in it. A failed verify means the
set is incomplete and must be retaken before work starts.

## Restore a set

```bash
# Whole repo back to the recorded HEAD, from the mirror
git clone /data/backups/<set>/<repo>.git restored
git -C restored checkout <recorded-head>

# Or from the bundle alone, if the mirror is gone
git clone /data/backups/<set>/<repo>.bundle restored
git -C restored branch -a
```

Generated CSS is not part of history; after any restore run
`php artisan emplowise:bundle-css` before serving or screenshotting.

## Sets

| Date | Label | Pre-change HEAD (site / app) | What followed |
| --- | --- | --- | --- |
| 2026-11-30 | `copy-diet-and-palette` | `129cffd` | Copy diet, warm-paper palette, flatter home/contact/what-we-do/why pages; branch `review/copy-diet-palette`, PR #5 |
| 2026-12-01 | `emplostart-positioning` | `65860fe` | EmploStart repositioned as a method against structural unemployment; branch `feat/emplostart-positioning`, PR #6. Site repo only; the standalone EmploStart app was not touched |
| 2026-12-01 | `emplostart-app-copy` | app `b6b573b` | Same frame applied to the standalone EmploStart app: method-not-toolbox hero, four routes, prompts read as the 14 letters; branch `copy/method-not-toolbox`, PR #2, deployed by pages.yml. App repo only; internal identifiers untouched |
| 2026-12-02 | `snapshot-both` | `ee586f9` / app `dcdb091` | Cold snapshot of both repos with clean trees, taken as a reference point rather than before a change. No pass followed it |
| 2026-12-05 | `team-hierarchy` | `112bfbb` | Team section rebuilt as a founder bar plus a three-report hierarchy; Samarah Nabil removed, Umama Jamal and Farooq added. Site repo only |
| 2026-12-05 | `logo-refresh` | `4f38c05` / app `dcdb091` | Brand icon replaced with the interlocking E monogram and green wedge across site rasters, favicons and the app lockup/icons; PR #10 site, PR #3 app |

## Undoing a pass

Prefer reverting forward on a branch over rewriting `main`:

```bash
git revert --no-commit 90551da..HEAD   # on the pass branch
git commit -m "revert: copy diet and palette pass"
```

If the pass was merged and deployed, revert on `main` and let the existing
publish workflow redeploy; do not force-push a published branch.
