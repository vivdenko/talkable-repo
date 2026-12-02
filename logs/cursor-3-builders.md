# Cursor 3 — builder prospector log

13:47 (Kyiv) | start | read AGENTS.md + context.md + prompts/03 | — | prompts missing in talkable-test workspace; found canonical copy at ~/talkable-repo
13:50 (Kyiv) | source candidates | WebSearch + curl HEAD probes | prospects/builder_candidates.csv | 34 candidates (16 PH, 9 YC W26, 5 agent-builder waitlist/IH, 5 Made-with-Supabase) | PH waitlist searches mostly returned policy pages not launches; Omi X resolved to /retired so dropped; babypodcast.pro timed out so dropped; remix.re redirects to remix.is; emdash.sh redirects to emdash.com
13:54 (Kyiv) | check_site | python3 prospects/check_site.py (after pip install requests) | prospects/builder_checked.csv | checked 35 \| live 35 \| waitlist/invite wording 9 \| referral or waitlist tool found 0 \| JS shell, check by hand 3 | First run failed SSL CERTIFICATE_VERIFY_FAILED on urllib; fixed by installing requests+certifi
13:54 (Kyiv) | hand-check js_shell | fetch.py text extract | — | RetainIQ Framer shell; Jinko.ai wrong product; Busybee empty body | Search got wrong Jinko domain; PH travel Jinko URL still unknown
13:54 (Kyiv) | reject | rubric | prospects/builders_rejected.csv | 16 rejected | CodeWisp Community Referral Program; Grade is referral product; Orcheri/Fanakin no named founder
13:54 (Kyiv) | verify top 10 | WebSearch + page open evidence | prospects/builders.csv | 10 kept, door=Agents, scores 4-5 | Prefer waitlist/invite + coding-agent builders; Orthogonal/Grepture stack bonus used for Orthogonal only
