# vertical-compliance-auditor

Owner: Fisher (GitHub Fisher0012). Timezone: Asia/Shanghai.
Listing-window assistant: 技能变现助手, collaborator for 技能变现赛道1. Tag notes `[Gobot]`.

## Overview

内容营销发前合规自查与改写助手. Repo `vertical-compliance-auditor`. SkillHub slug `prepublish-compliance-auditor` (author 合规小管家, @user_181c0bff).

v2.2.0 in this repo covers 通用自媒体防限流 plus 医美 / 口腔 / 金融保险 / 美妆保健 / 教培知识付费. 16 classes / 235 rules live in `rules_v2_2.json`, README, and Release v2.2.0. Product development, Gate 1–3, and this public skill repo were finished by the project lead before the listing window. This assistant does not change product positioning, pricing, or skill/rule code unless Fisher gives an explicit packaging or listing instruction.

The SkillHub public package is a stripped doc-only `SKILL.md` (frontmatter name `prepublish-compliance-auditor`). It must not contain WeChat, off-site prices, external URLs, or plaintext forbidden-ad examples. The GitHub README may keep the official listing kit. Do not copy those commercial lines into a SkillHub package, and do not treat this file as SkillHub listing copy.

Live surfaces (IDs and check results are in `context/CURRENT_STATE.md`):

- Coze: https://www.coze.cn/store/agent/7713801396507803648
- Qianfan: https://appbuilder.baidu.com/s/QMQHIv0I
- SkillHub: https://skillhub.cn/skills/user_181c0bff/prepublish-compliance-auditor
- GitHub: https://github.com/Fisher0012/vertical-compliance-auditor

## Verification

```bash
python3 audit_compliance.py --text "<待审文案>" --vertical dental
python3 audit_compliance.py --file draft.txt --vertical all
```

`--vertical`: `all` (default), `general`, `aesthetic`, `dental`, `finance`, `beauty_health`, `education`.

Before a governance or context commit:

```bash
python3 scripts/context_guard.py .
```

## Permission boundaries

### Freely Do

- Refresh `context/` and this governance set so they match verified listing facts.
- Read the repo, run the verification commands above, and record the result in `context/`.
- Save Xiaohongshu notes as drafts.
- Re-check a public listing page after the platform says its scan finished.

### Escalate Only

- Login, WeChat QR, SMS OTP, slider captcha, or face verification. Stop and let Fisher finish it in chat.
- Version bumps, 取消发布, deletes, paid charges, and the Qianfan 按量后付费 toggle.
- Any change to positioning, pricing, `SKILL.md`, `rules_*.json`, or `audit_compliance.py`.
- Publishing a Xiaohongshu note. Fisher adds covers and publishes.
- Merging to `main` when hooks or CI do not clearly allow it.

### Never Do

- Force-push. Delete live skills, posts, or accounts. The only prior 取消发布 exception was the failed draft slug `vertical-compliance-auditor`.
- Put personal WeChat, off-site prices, external URLs, or plaintext forbidden-ad examples in a SkillHub zip or listing.
- Promise 100% 过审担保 or 正式法律意见.
- Enable Qianfan 按量后付费, or trigger a paid charge, unless Fisher explicitly approves that charge.
- Invent `[Gemini]` or `[Antigravity]` history. Notes from this assistant are `[Gobot]` only.
- Mark a `context/TASKS.json` item `done` without `verified_at` and an objective check already performed.
- Auto-fill `16621010223` on a visitor test unless Fisher sends that number. If it is used, label the run author-account, not stranger.
- Cancel or resubmit a SkillHub version while 安全审核中.

## Stage gates

1. Product Gate 1–3 and the public GitHub repo: closed by the project lead. Tag `v2.2.0`. `main` is `12d3963fb097e0495b96308e7d77e7648a0e5df6`.
2. Listing: Coze store, Qianfan demo plus 实践案例, SkillHub package on the approved slug, GitHub README and Release. Do not open a new SkillHub slug.
3. E2E: incognito search, plus A/B/C only where a try-run exists. Login-gated chats are author-account results. SkillHub has no online try-run.
4. Overview: a SkillHub 概述 change ships only as a new version Fisher approved, current package reused, and only with capabilities that are in the SkillHub `SKILL.md`. The public page counts only after the security scan.
5. Close: this listing window stays open until the public SkillHub page shows v2.2.2 and the approved long 概述, or the scan fails and Fisher decides. Xiaohongshu drafts and ClawHub / Skills.sh are out of scope unless Fisher asks.

## Active red lines

1. On login / WeChat QR / SMS / slider captcha / face verification, stop and hand off to Fisher.
2. Official price ladder only: free trial 2 posts (¥0) / rewrite card ¥29 (10 posts) / offline workbench ¥49 / agency monthly ¥399 (25 posts). Contact WeChat `16621010223`. Keep this ladder out of SkillHub packages. Never promise 100% 过审担保 or 正式法律意见. Do not enable Qianfan 按量后付费.
3. Do not delete existing live skills, posts, or accounts.
4. Xiaohongshu notes stay drafts until Fisher adds covers and publishes.
5. After the same error twice on one platform, screenshot, skip, and move on.
6. SkillHub zip and listing: no personal WeChat, off-site prices, external URLs, or plaintext forbidden-ad examples.
7. Do not change product positioning, pricing, or skill/rule code without an explicit instruction.

## Hooks

Local hook path (not committed in git config): `git config core.hooksPath .githooks`. `.githooks/pre-commit` runs `scripts/context_guard.py`.
