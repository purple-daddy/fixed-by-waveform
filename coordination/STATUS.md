# Fixed by Waveform — status (start here)
Updated: 2026-12-16 08:50 by Lane F9
- 12-17: the audit runs on newmini (see below). The laptop run is retired.
- Built from the claude.ai artifact (L6HU2oVxBytWogiipLDrQA): 64 gripes (6 fixed, 3 partly, 19 not fixed, 29 not checked, 7 can't verify).
- PUBLIC since 2026-10-23 (Jay said yes via the Coordinator): https://purple-daddy.github.io/fixed-by-waveform/ (GitHub Pages from docs/, repo purple-daddy/fixed-by-waveform is public). The page keeps a noindex tag (not in search engines) until Jay wants it searchable.
- Weekly audit now runs on newmini, not the laptop: a Claude scheduled task (Sonnet, created by the Coordinator) runs `python3 scripts/audit_weekly.py --print-prompt`, does the research with web search, saves the answer, and runs `--findings <file>`. The laptop LaunchAgent com.purpledaddy.fixedbywaveform.audit is confirmed OFF (among the 14 laptop jobs turned off on 12-07). Scheduled task fixed-by-waveform-weekly runs Saturdays 06:20. New gripes auto-add only from verified transcript quotes that show the gripe; fixes go to the review file (gitignored). A run that lists no episodes checked fails and does not move the lookback.
- Speaker names: all 29 named raisers are marked unverified (shown as "unknown") until someone checks the audio (add.py raised).
