# Cursor 3 — builder prospector log

13:47 (Kyiv) | start | read AGENTS.md + context.md + prompts/03 | — | prompts missing in talkable-test workspace; found canonical copy at ~/talkable-repo
13:50 (Kyiv) | source candidates | WebSearch + curl HEAD probes | prospects/builder_candidates.csv | 34 candidates (16 PH, 9 YC W26, 5 agent-builder waitlist/IH, 5 Made-with-Supabase) | PH waitlist searches mostly returned policy pages not launches; Omi X resolved to /retired so dropped; babypodcast.pro timed out so dropped; remix.re redirects to remix.is; emdash.sh redirects to emdash.com
13:54 (Kyiv) | check_site | python3 prospects/check_site.py (after pip install requests) | prospects/builder_checked.csv | checked 35 \| live 35 \| waitlist/invite wording 9 \| referral or waitlist tool found 0 \| JS shell, check by hand 3 | First run failed SSL CERTIFICATE_VERIFY_FAILED on urllib; fixed by installing requests+certifi
13:54 (Kyiv) | hand-check js_shell | fetch.py text extract | — | RetainIQ Framer shell; Jinko.ai wrong product; Busybee empty body | Search got wrong Jinko domain; PH travel Jinko URL still unknown
13:54 (Kyiv) | reject | rubric | prospects/builders_rejected.csv | 16 rejected | CodeWisp Community Referral Program; Grade is referral product; Orcheri/Fanakin no named founder
13:54 (Kyiv) | verify top 10 | WebSearch + page open evidence | prospects/builders.csv | 10 kept, door=Agents, scores 4-5 | Prefer waitlist/invite + coding-agent builders; Orthogonal/Grepture stack bonus used for Orthogonal only

## Red-team fixes (16:46 Kyiv)

### Count reconcile (original 35 checked)
35 checked = 6 kept-from-original + 16 rejected + 13 passed-but-scored-lower
- kept-from-original (still in builders.csv): Solo, Artifact, Emdash, Remix, Cue, Fixture
- rejected (builders_rejected.csv): CodeWisp, Grade, Ashr, Perfectly, REV1, Alsona, Jinko, Busybee, RetainIQ, Fanakin, Orcheri, Pocket, Corner.Cool, Lovelee, Vitra.ai, Scalekit
- passed-but-scored-lower: Superrelay, Bifura, Wanaka Studio, RankSpot, Nevermind, RecPix, Post Bridge, Grepture, TripMaster, Skiss, Hexby, Orthogonal, beacon.sh
- newly sourced for gated segment (not in the 35): Aurora, Forge, COLLASTRA, Miko

### Row changes (before -> after)
- b01: Skiss (open signup https://app.skiss.co/signup) -> Aurora (waitlist https://getaurora.app/)
- b02: Solo -> Solo (kept gated); signal: unlinked waitlist claim -> URLs https://thesolo.ai/ + https://www.linkedin.com/posts/rahulchandrasekaran_anyone-can-vibe-code-an-app-in-a-weekend-activity-7479900942415343616-AV3l
- b03: Artifact -> Artifact (kept gated); signal: unlinked -> URLs https://www.artifactstudio.ai/ + https://www.artifactstudio.ai/about
- b04: Hexby (open signup https://hexby.ai/signup/) -> Forge (waitlist https://forge.coursion.studio/)
- b05: Emdash -> Emdash (kept gated); signal: unlinked -> https://emdash.com/ + https://www.ycombinator.com/companies/emdash
- b06: Remix -> Remix (kept gated); signal: unlinked -> https://remix.is/ + https://www.ycombinator.com/companies/remix-3
- b07: Cue -> Cue (kept gated); signal: unlinked -> https://www.cuedesign.space/llms-full.txt + https://x.com/Alok619308
- b08: Fixture -> Fixture (kept gated); signal: YC-only -> https://www.fixture.ai/ + https://www.ycombinator.com/companies/fixture + https://x.com/matthewriley
- b09: Orthogonal (open signup; overstated Supabase auth from image hosts) -> COLLASTRA (waitlist https://collastra.dev/faq); auth note dropped with replacement
- b10: beacon.sh (open signup) -> Miko (waitlist https://www.getmiko.app/early-access)

### Notes
- builder_checked.csv had no unused gated rows that passed the rubric (Perfectly/Pocket/Orcheri already rejected). Sourced 4 new gated coding-agent products instead of writing "open signup".
- Segment now 10/10 gated (waitlist / request access / invite-only / early access).
