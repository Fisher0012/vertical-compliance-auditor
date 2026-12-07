# 内容营销发前合规自查与改写助手 (`vertical-compliance-auditor` v2.2.3)

> 不是几百字纯提示词套壳——内置 **16 大类 235 条确定性 Python 规则引擎**（`rules_v2_2.json`）+ NFKC 拆字/全角穿透 + **15 字否定科普防误杀窗口**；经 30/30 黄金回归与 **48 条真实公开行政处罚罚单独立盲测（100% 检出 / 0.0% 误报 / 5000 字仅 2.75ms）**。**100% 本地零外联，腾讯 SkillHub 科恩 + 云鼎安全双绿认证，全部功能与单文件离线 HTML 工作台免费开源。**

## 3 种零门槛使用方式（全部免费开源）

### 方式 1：WorkBuddy / 腾讯 SkillHub 一键安装（主推，对话即用）
在 **WorkBuddy** 或 **SkillHub** 搜索全名 **「内容营销发前合规自查与改写助手」**（或 slug `prepublish-compliance-auditor`）一键安装，把待发稿直接粘进对话框即可秒级排雷并输出保留卖点的绿灯净稿。

### 方式 2：单文件离线 HTML 网页工作台（免装 Python，断网双击即用）
直接在本仓库 [Release `v2.2.3`](https://github.com/Fisher0012/vertical-compliance-auditor/releases/tag/v2.2.3) 下载 **`compliance-auditor-v2.2.html`**（仅 ~51KB）：
- 浏览器双击直接打开，100% 本地运行、商业未发草稿绝不上传云端；
- 支持行内红/黄灯双向定位、短语级「一键替换」、多步撤销与一键复制净稿。

### 方式 3：Claude Code / Cursor / 本地命令行直跑（零第三方依赖）
```bash
npx skills add Fisher0012/vertical-compliance-auditor
# 或本地 Python 3.9+ 直跑：
python3 audit_compliance.py --text "<待审文案>" --vertical dental
python3 audit_compliance.py --file draft.txt --vertical all
```
`--vertical` 完整支持 6 大赛道：`all`（全行业）、`general`（通用自媒体防限流）、`aesthetic`（医美）、`dental`（口腔）、`finance`（金融保险）、`beauty_health`（美妆保健）、`education`（教培知识付费）。

## 覆盖的 16 大高危风险类别（235 条确定性规则）
- **红灯必改（FAIL）**：广告法极限排名；医疗效果/治愈率/见效时间保证；虚构医疗体验或前后对比背书；宣称无痛/零风险；金融保本保收益与最低收益承诺；非法荐股与保险虚假停售；违规信贷；贬低同行；普通食品/保健品宣称疗效或美妆违规功效；教培/副业保过押题与确定性收入承诺。
- **黄灯提醒（WARN）**：平台站内违规导流暗语、伪素人软广、片面历史收益、容貌焦虑、知识付费焦虑营销、自媒体诱导互动与标题党限流词。
- **语境保护（INFO · 防误杀）**：内置 15 字分句否定窗口，自动识别「绝不承诺 / 切勿轻信 / 严禁宣传 / 反诈科普」等避坑科普语境并自动降级放行，告别传统查词工具“一刀切误杀”。

## 免责声明
本工具基于公开法律法规及主流平台公开审核规则提供发前风险自查与表达优化参考，不构成正式法律意见或平台 100% 过审担保。如需企业级私有规则库定制，欢迎通过本仓库 Issues 反馈。
