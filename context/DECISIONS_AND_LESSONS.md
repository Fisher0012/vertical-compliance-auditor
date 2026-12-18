# DECISIONS_AND_LESSONS

Append-only. Add a new entry to reverse a decision. Do not rewrite an accepted entry in place.

## Mini-ADRs

### ADR-001 — SkillHub package is stripped and doc-only

- Date: 2026-11-30
- Decision: SkillHub v2.1.2 is a stripped doc-only package (`SKILL.md` only) after v2.1.0 and v2.1.1 failed content review for 违法违规内容.
- Rationale: Review rejected packages that contained WeChat, prices, links, or forbidden-example sentences.
- Explicitly Rejected Alternatives: Republishing the full rules JSON / `.py` pack on SkillHub. Leaving the failed v2.1.0 / v2.1.1 content unchanged.
- Status: Accepted

### ADR-002 — Upgrade the approved SkillHub slug; copy v2.2 text verbatim

- Date: 2026-11-30
- Decision: Upgrade the live SkillHub skill by 更新 of the approved slug, not a new slug. Copy Coze and Qianfan name, intro, greeting, and system prompt verbatim from the v2.2 pack.
- Rationale: Keep the approved slug and the public URLs.
- Explicitly Rejected Alternatives: Creating a brand-new SkillHub slug for v2.2.0.
- Status: Accepted

### ADR-003 — SkillHub 概述 persists only on a new published version

- Date: 2026-12-01
- Decision: A SkillHub custom 概述 persists only when it is published as a new version. Fisher approved 2.2.1 (short v2.2.0 / 16-class 概述, package reused) and then 2.2.2 (long professional 概述, package reused).
- Rationale: 更新 with the version left at 2.2.0 returned 409 VERSION_EXISTS. 编辑概述 保存 alone did not change the public tab.
- Explicitly Rejected Alternatives: Changing `SKILL.md` just to make the listing look long. Bumping the version without Fisher approval (the first attempt stayed blocked until he chose 提交 2.2.1).
- Status: Accepted

### ADR-004 — Long 概述 states only SkillHub-pack capabilities

- Date: 2026-12-01
- Decision: The long SkillHub 概述 (~4368 汉字, 8 sections: 定位 / 适用场景 / 用法 / 16类拆解 / 语境防误判 / 输出 / 边界 / FAQ) states only capabilities present in the SkillHub `SKILL.md`. It does not include plaintext forbidden-ad examples, 235-rule counts, or the 15-字否定窗 when those are not in the SkillHub pack.
- Rationale: Fisher said the 4-bullet 概述 was too thin versus peers (7k–25k chars). SkillHub review had already failed on forbidden examples. The pack `SKILL.md` lacks some details that exist in this GitHub repo.
- Explicitly Rejected Alternatives: Copying competitor overview text. Inventing modules (三引擎, IRAC, and similar). Padding to 15k chars.
- Status: Accepted

### ADR-005 — Coze and Qianfan A/B/C are author-account sessions

- Date: 2026-12-01
- Decision: Record Coze and Qianfan A/B/C as author-account sessions (deniro / shangshouxin), not true stranger chats, after Fisher still provided 16621010223 for login.
- Rationale: Both platforms gate chat behind login, and Fisher asked to type the number.
- Explicitly Rejected Alternatives: Reporting those chats as anonymous visitor results. Skipping A/B/C (t16u: 不要漏测).
- Status: Accepted

## Reflexions

### R-001 — SkillHub 概述 did not change without a new version

- Symptom: The SkillHub 概述 did not appear on the public page after 编辑概述 保存, or after 更新 at the same version.
- Root Cause: The public 概述 is bound to a published version. 2.2.0 already existed (409).
- Trigger: Leftover v2.1.2 / 12-class 概述 after the v2.2.0 package publish.
- New Rule: To change the SkillHub 概述, submit a new version with 复用当前版本, after Fisher approves the version bump.

### R-002 — Coze extra-auth rejected a reused OTP

- Symptom: Coze extra-auth SMS rejected the first OTP with 验证信息不正确.
- Root Cause: The first OTP cannot be reused for the second 需要额外认证 step.
- Trigger: The user re-submitted 361866.
- New Rule: Request a fresh OTP for Coze / Volcengine extra-auth. Never reuse the first code.

### R-003 — Qianfan composer dropped characters and froze

- Symptom: The Qianfan composer dropped characters, then froze, when typed character-by-character.
- Root Cause: That input path is unreliable on the share page.
- Trigger: The first A/B/C attempt.
- New Rule: Paste or fill the full question in one shot (Playwright `fill` on 请输入你的问题), then click send. If the tab sticks, open a new tab rather than retrying the frozen field.

### R-004 — Incognito chats were author sessions

- Symptom: Incognito "stranger" chats were actually author sessions.
- Root Cause: Visitor chat requires login, and the only number used was the author number.
- Trigger: Fisher could not type the phone field and sent 16621010223.
- New Rule: Do not auto-fill 16621010223 for visitor tests unless Fisher sends it. If it is used, label the results author-account, not stranger.

### R-005 — Public SkillHub page lags the author dashboard

- Symptom: The public SkillHub page lags the author dashboard after 更新.
- Root Cause: Automatic security scan (云鼎 / 科恩). Tooltip 预计 60 分钟内完成.
- Trigger: The 2.2.1 and 2.2.2 submits.
- New Rule: Treat HTTP 201 plus 审核中 as submitted-not-live. Confirm the public 概述 only after the scan. Do not resubmit or cancel while scanning.
