# Fixed by Waveform — log (newest at the top)

## 2026-12-17 09:52 — Standby B (Fitbod added by hand)
- Fitbod ("Fitbod sidebar and calendar broke after the iPhone Duo update", 11-06 episode) added by hand through scripts/add.py, commit c342bcb (pushed). Approved by hand, Coordinator, 12-17; read in the transcript (around 06:24 to 07:31, 11-06 episode).
- Rocket Money, X Chat fix and Google built-in cars fix stay in reference/review.json.

## 2026-12-17 09:50 — Standby B (audit on newmini, first live run)
- Audit now takes a research file (`--findings`), checked by the same gates. A run that lists no episodes checked, or no episode after the last audit when that is over 8 days old, fails and does not move the lookback. Quotes must show the gripe itself. Commits c86e7f3, a9bb114 (pushed).
- First live run on newmini, with the research of 2026-12-17: 2 gripes published, commit 1ff852a, pushed: "YouTube Studio publish buttons show only half the time on Firefox" (10-30 episode) and "Instagram controls cover the send button on the iPhone Duo outer screen" (11-13 episode). Checked: the live page is byte-identical to docs/index.html (sha256 b7f9d922...).
- Held in review: Fitbod (its gripe sentence does not name Fitbod, so the company-name gate refuses it), Rocket Money (same gate), X Chat fix (name gate), Google built-in cars partial fix (fix goes to review by default).
- Fix checks are thin: four research passes over the 48 open items; most "no fix found" rests on search snippets. Treat them as not checked.
- The laptop LaunchAgent is retired (should be unloaded there; not done from here).
## 2026-12-16 08:50 — Lane F9 (audit fix A9-16, Jay's yes 12-16)
- The weekly job now keeps claude's reason (from its JSON answer) and sends a Lanes note (claudesuckz/tools/tell-jay) when the run fails, or
  when the build or push fails. 5 tests (tests/test_audit_weekly.py). Reviews: security + correctness, their points applied.
- Not checked: whether the Sunday run on the laptop succeeds today (its logs are only there). The laptop needs a git pull.

## 2026-11-11 12:35 — Audit helper (view-only)
- Wrote AUDIT-2026-11-11.md: the weekly LaunchAgent audit has failed 3 Sundays running (claude exited 1, error text blank). No code changed.
## 2026-10-23 23:10 — Standby 09 (public)
- Jay said yes (23:0x on 10-23, via the Coordinator): repo made PUBLIC and GitHub Pages turned on by the Coordinator; https://purple-daddy.github.io/fixed-by-waveform/ answers 200 (checked: the fan-made line is on the page, no host first names in the page). The Coordinator also loaded the weekly LaunchAgent. Updated STATUS, EVERYTHING-JAY-NEEDS-TO-DO, README rows, web-addresses.json, URL plan.

## 2026-10-23 21:14 — Standby 09 (review fixes)
- Independent review (Sonnet): fixed the host first names that still showed in free text on unverified items (originals kept in gitignored reference/attributions-unverified.json; build.py now refuses them); footer wording; audit hardening: https hosts must be globally routable, hostile URLs can't crash the run, linear-time page-text extraction with a 30 s fetch cap, quote must match word for word, new gripes auto-add only from podscripts.co / pod.wave.co with the company named in the quote and a clean validation, FIXES GO TO THE REVIEW FILE by default (--auto-fixes to change), items.json re-read before writing, atomic write, only the two files this job writes are committed, claude -p loads project settings only.
- Real dry runs through claude -p work (search ok): 0 new items since 2026-10-01 and 0 verified fixes, nothing written.

## 2026-10-23 21:08 — Standby 09 (set up)
- Project created from the artifact: data split into data/items.json + data/meta.json, template with a strict CSP, https-only links, aria labels, a prominent fan-made banner, "raised by" gated on verification, build.py rules (fixed needs a source link). Checked at 375 px: no overflow, 64 items, search works.
- scripts/audit_weekly.py written and tested with a fake answer (unverifiable items go to review).
