# 通用自媒体防限流 · 五大高监管行业发前合规预审与保转化改写 AI Skill (`vertical-compliance-auditor` v2.2.0)

面向小红书、抖音/视频号、微信公众号的**发前合规自查与保转化改写 AI Skill**。覆盖**通用自媒体发前防限流**，以及医美、口腔、金融保险、美妆保健、教培知识付费 **5 大高监管行业**。内置 **16 大类 / 235 条确定性规则**（`rules_v2_2.json`），支持拆字与全角变体识别（如 `全 网 最 强`、`１００％有效`）及 **15 字分句否定科普防误判**，并输出保留转化卖点的合规改写建议。

## 一键安装到主流 AI 工具

### Claude Code / Cursor / Codex / Gemini（支持 Agent Skills 标准）
```bash
npx skills add Fisher0012/vertical-compliance-auditor
```

### WorkBuddy / SkillHub
直接在 SkillHub 搜索 `vertical-compliance-auditor` 安装，或在 WorkBuddy「技能 → 添加技能 → 上传技能」中导入本仓库 Release [`v2.2.0`](https://github.com/Fisher0012/vertical-compliance-auditor/releases/tag/v2.2.0) 中的 `track1-compliance-auditor-skill-v2.2.zip`。

### 本地命令行直接调用（零第三方依赖，仅需 Python 3.9+）
```bash
python3 audit_compliance.py --text "<待审文案>" --vertical dental
python3 audit_compliance.py --file draft.txt --vertical all
```

`--vertical` 可选：`all`（默认，全行业）、`general`（通用自媒体）、`aesthetic`（医美）、`dental`（口腔）、`finance`（金融保险）、`beauty_health`（美妆保健）、`education`（教培知识付费）。

## 已上线体验 / 平台入口
- 扣子 Coze: https://www.coze.cn/store/agent/7713801396507803648
- 百度千帆: https://appbuilder.baidu.com/s/QMQHIv0I
- SkillHub: https://skillhub.cn/skills/user_181c0bff/prepublish-compliance-auditor

## 覆盖的 16 大高危风险类别
- **红灯必改（FAIL）**：广告法极限排名；医疗效果、治愈率与见效时间保证；专家/患者/前后对比或虚构医疗体验背书；宣称无痛/零风险/无副作用；金融保本保收益与最低收益承诺；非法荐股与保险虚假停售；违规信贷（无视征信/无成本/秒到账/隐瞒年化利率）；贬低同行与低价医疗促销；普通食品/保健品疾病治疗功能或美妆违规功效宣称；教培、考证或副业课程保过、押题及确定性收入承诺。
- **黄灯提醒（WARN）**：平台站内违规导流暗号、伪素人软广、片面历史收益与存款不当类比、容貌焦虑与夸张比喻、知识付费焦虑或伪免费低价引流、自媒体诱导互动与标题党限流表达。
- **语境保护（INFO）**：自动识别「绝不承诺 / 严禁宣传 / 切勿轻信 / 并非 / 反诈科普」等否定与避坑语境，防止把合规科普误判为红灯。

## 非技术团队自用版 & 托管服务
- **¥49 一次性买断 · 零安装离线改稿工作台**：51KB 单文件 HTML，双击浏览器即用、100% 离线不上传文案，支持正文点击标红联动、短语级一键替换、多步撤销与一键复制改后净稿。
- **¥29 / 10 篇 保转化改写次卡**（90 天有效，24h 异步交付）｜**¥399 / 月 机构托管月包**（上限 25 篇/月，零会议）。
- **免费体验 2 篇待发稿 / 获取离线工具**：添加微信 `16621010223`（备注「GitHub合规」）。

## 免责声明
本工具基于公开法律法规（《广告法》《医疗广告管理办法》《食品安全法》《化妆品监督管理条例》及金融营销宣传规范等）及主流平台公开审核规则提供发前风险拦截与表达参考，不构成正式法律意见或平台 100% 过审担保。
