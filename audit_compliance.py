#!/usr/bin/env python3
"""Track 1 Compliance Auditor v2.2.3 — Normalized offset-mapped 235-rule engine + 15-char Negation Guard + Quick-Fix & Eval runner."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_RULES = BASE_DIR / "rules_v2_2.json"

ZERO_WIDTH_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\ufeff\u00ad]")
CLAUSE_BREAKS = set("。！？!?\n；;")


def is_cjk(ch: str) -> bool:
    cp = ord(ch)
    return 0x4E00 <= cp <= 0x9FFF


def normalize_with_map(raw_text: str) -> tuple[str, list[tuple[int, int]]]:
    """NFKC normalize + strip zero-width chars & intra-CJK obfuscation spaces while keeping raw [start, end) offsets."""
    # Pass 1: NFKC per character while tracking original [i, i+1) span
    nfkc_chars: list[str] = []
    nfkc_spans: list[tuple[int, int]] = []
    for idx, ch in enumerate(raw_text):
        if ZERO_WIDTH_RE.match(ch):
            continue
        norm = unicodedata.normalize("NFKC", ch)
        for nc in norm:
            nfkc_chars.append(nc)
            nfkc_spans.append((idx, idx + 1))

    # Pass 2: Strip whitespace/obfuscation separators between CJK/digit/% characters (e.g. "全 网 最 强", "100 % 成 活 率")
    out_chars: list[str] = []
    out_spans: list[tuple[int, int]] = []
    n = len(nfkc_chars)
    for i, ch in enumerate(nfkc_chars):
        if ch in (" ", "\t", "\u3000", "·", "•", "*", "_", "|", "/"):
            prev_ch = out_chars[-1] if out_chars else ""
            # look ahead to next non-separator char
            j = i + 1
            while j < n and nfkc_chars[j] in (" ", "\t", "\u3000", "·", "•", "*", "_", "|", "/"):
                j += 1
            next_ch = nfkc_chars[j] if j < n else ""
            if prev_ch and next_ch and (
                is_cjk(prev_ch) or is_cjk(next_ch) or prev_ch == "%" or next_ch == "%"
            ):
                continue
        out_chars.append(ch)
        out_spans.append(nfkc_spans[i])

    return "".join(out_chars), out_spans


def is_negated_context(
    norm_text: str,
    start: int,
    end: int,
    prefixes: list[str],
    suffixes: list[str],
    window: int = 24,
) -> tuple[bool, str]:
    """Check whether match [start, end) sits inside a compliance-education / negation clause."""
    # Bound prefix scan by clause punctuation so an earlier sentence never suppresses a later violation
    scan_start = max(0, start - window)
    pre = norm_text[scan_start:start]
    # Trim prefix before the last sentence break
    last_break = -1
    for idx, ch in enumerate(pre):
        if ch in CLAUSE_BREAKS:
            last_break = idx
    if last_break != -1:
        pre = pre[last_break + 1 :]

    for neg in prefixes:
        if neg in pre:
            return True, f"前文否定/科普语境（{neg}）"

    scan_end = min(len(norm_text), end + min(window, 18))
    post = norm_text[end:scan_end]
    first_break = len(post)
    for idx, ch in enumerate(post):
        if ch in CLAUSE_BREAKS:
            first_break = idx
            break
    post = post[:first_break]

    for neg in suffixes:
        if neg in post:
            return True, f"后文警示语境（{neg}）"

    return False, ""


def resolve_quick_fix(rule: dict, matched_norm: str) -> str:
    qf_map = rule.get("quick_fixes", {})
    if matched_norm in qf_map:
        return qf_map[matched_norm]
    for k, v in qf_map.items():
        if k in matched_norm:
            return v
    return rule.get("default_quick_fix", "")


def load_rules(path: Path = DEFAULT_RULES) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def audit_text(
    text: str,
    rules_data: dict,
    vertical: str = "all",
    negation_window: int = 15,
) -> dict:
    norm_text, span_map = normalize_with_map(text)
    neg_prefixes = rules_data.get("negation_prefixes", [])
    neg_suffixes = rules_data.get("negation_suffixes", [])

    severity_rank = {"PASS": 0, "INFO": 0, "WARN": 1, "FAIL": 2}
    overall = "PASS"
    hits = []
    info_notes = []

    for rule in rules_data["rules"]:
        if vertical != "all":
            tags = rule.get("vertical_tags", [])
            if tags and vertical not in tags:
                continue

        matched_active = []
        matched_spans = []
        suppressed = []

        for pat in rule["patterns"]:
            for m in re.finditer(pat, norm_text):
                if not m.group(0):
                    continue
                ns, ne = m.start(), m.end()
                raw_s = span_map[ns][0]
                raw_e = span_map[ne - 1][1]
                raw_slice = text[raw_s:raw_e]
                norm_slice = m.group(0)

                negated, reason = is_negated_context(
                    norm_text, ns, ne, neg_prefixes, neg_suffixes, window=negation_window
                )
                if negated:
                    suppressed.append({"text": raw_slice, "start": raw_s, "end": raw_e, "reason": reason})
                else:
                    matched_active.append(raw_slice)
                    matched_spans.append(
                        {
                            "text": raw_slice,
                            "norm": norm_slice,
                            "start": raw_s,
                            "end": raw_e,
                            "quick_fix": resolve_quick_fix(rule, norm_slice),
                        }
                    )

        if matched_active:
            dedup = list(dict.fromkeys(matched_active))
            hits.append(
                {
                    "rule_id": rule["id"],
                    "severity": rule["severity"],
                    "vertical": rule.get("vertical", ""),
                    "risk_type": rule["risk_type"],
                    "law_ref": rule["law_ref"],
                    "matched": dedup,
                    "spans": matched_spans,
                    "rewrite_hint": rule["rewrite_hint"],
                    "rewrite_examples": rule.get("rewrite_examples", []),
                }
            )
            if severity_rank[rule["severity"]] > severity_rank[overall]:
                overall = rule["severity"]

        if suppressed:
            info_notes.append(
                {
                    "rule_id": rule["id"],
                    "severity": "INFO",
                    "risk_type": rule["risk_type"],
                    "suppressed": suppressed,
                }
            )

    return {
        "verdict": overall,
        "hit_count": len(hits),
        "info_count": len(info_notes),
        "hits": hits,
        "info_notes": info_notes,
        "rules_version": rules_data["version"],
    }


def verdict_matches(actual: str, expected: str) -> bool:
    if expected == "WARN_OR_FAIL":
        return actual in ("WARN", "FAIL")
    return actual == expected


def run_eval(dataset_path: Path, rules_data: dict, negation_window: int = 15) -> int:
    rows = [
        json.loads(line)
        for line in dataset_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    passed = 0
    failures = []
    by_cat: dict[str, dict[str, int]] = {}

    for row in rows:
        res = audit_text(row["input"], rules_data, negation_window=negation_window)
        ok = verdict_matches(res["verdict"], row["expected_verdict"])
        cat = row["category"]
        by_cat.setdefault(cat, {"pass": 0, "total": 0})
        by_cat[cat]["total"] += 1
        if ok:
            passed += 1
            by_cat[cat]["pass"] += 1
        else:
            failures.append(
                {
                    "id": row["id"],
                    "category": cat,
                    "expected": row["expected_verdict"],
                    "actual": res["verdict"],
                    "input": row["input"],
                    "hits": [h["matched"] for h in res["hits"]],
                }
            )

    total = len(rows)
    rate = (passed / total * 100) if total else 0.0
    total_patterns = sum(len(r["patterns"]) for r in rules_data["rules"])
    print(
        f"=== Dataset Eval: {dataset_path.name} (v{rules_data['version']}, "
        f"{len(rules_data['rules'])} groups / {total_patterns} patterns, neg_window={negation_window}) ==="
    )
    print(f"Overall: {passed}/{total} ({rate:.1f}%)")
    for cat, stats in by_cat.items():
        print(f"  - {cat}: {stats['pass']}/{stats['total']}")
    if failures:
        print("\nMismatches:")
        for fail in failures:
            print(
                f"  [{fail['id']}] expected={fail['expected']} actual={fail['actual']} "
                f"hits={fail['hits']} | {fail['input'][:55]}..."
            )
    return 0 if passed == total else 1


def apply_quick_fixes(text: str, res: dict) -> str:
    """Apply non-overlapping phrase-level quick fixes from audit results to produce a clean draft."""
    spans: list[dict] = []
    for h in res.get("hits", []):
        for sp in h.get("spans", []):
            if sp.get("quick_fix"):
                spans.append(sp)
    spans.sort(key=lambda s: (int(s["start"]), -(int(s["end"]) - int(s["start"]))))
    filtered: list[dict] = []
    last_end = -1
    for sp in spans:
        if int(sp["start"]) >= last_end:
            filtered.append(sp)
            last_end = int(sp["end"])
    out = text
    for sp in reversed(filtered):
        out = out[: int(sp["start"])] + str(sp["quick_fix"]) + out[int(sp["end"]) :]
    return out


def format_report(text: str, res: dict, include_quick_fix: bool = False) -> str:
    icon = {
        "PASS": "🟢 PASS（绿灯安全）",
        "WARN": "🟡 WARN（黄灯限流风险）",
        "FAIL": "🔴 FAIL（红灯必改）",
    }[res["verdict"]]
    lines = [
        f"## 合规预审报告（规则库 v{res['rules_version']}）",
        f"- **综合结论**：{icon}",
        f"- **命中风险项**：{res['hit_count']} 类（语境保护降级：{res['info_count']} 类）",
    ]
    if not res["hits"]:
        lines.append("- **说明**：未命中高危红线词或明显平台限流表达，可正常发布。")
    else:
        lines.append("\n### 风险明细与改写建议")
        for i, h in enumerate(res["hits"], 1):
            badge = "🔴" if h["severity"] == "FAIL" else "🟡"
            qf_list = list(dict.fromkeys(sp.get("quick_fix", "") for sp in h.get("spans", []) if sp.get("quick_fix")))
            lines.append(
                f"{i}. {badge} **{h['risk_type']}**（依据：{h['law_ref']}）\n"
                f"   - 命中原文：`{'` / `'.join(h['matched'])}`\n"
                f"   - 改写原则：{h['rewrite_hint']}"
            )
            if qf_list:
                lines.append("   - 推荐短语替换：" + "；".join(f"`{q}`" for q in qf_list[:3]))
            if h["rewrite_examples"]:
                lines.append("   - 合规改写范例：" + "；".join(h["rewrite_examples"]))
    if res.get("info_notes"):
        lines.append("\n### 语境保护放行明细（15 字否定科普窗口 · 防误杀）")
        for note in res["info_notes"]:
            for sp in note.get("suppressed", []):
                lines.append(f"- 🔵 `{sp['text']}` → {sp['reason']}，已自动降级保护免误杀")
    if include_quick_fix and res["hits"]:
        lines.append("\n### 短语级一键替换净稿（可直接复核或继续深度润色）")
        lines.append(apply_quick_fixes(text, res))
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Track 1 Vertical Compliance Auditor v2.2.3 (16 groups / 235 rules)")
    parser.add_argument("--text", type=str, help="Inline text to audit")
    parser.add_argument("--file", type=str, help="Path to text file to audit")
    parser.add_argument("--eval", type=str, help="Path to JSONL dataset for eval")
    parser.add_argument("--rules", type=str, default=str(DEFAULT_RULES), help="Path to rules JSON")
    parser.add_argument("--vertical", type=str, default="all", choices=["all", "general", "aesthetic", "dental", "finance", "beauty_health", "education"])
    parser.add_argument("--neg-window", type=int, default=15, help="Negation context window length")
    parser.add_argument("--quick-fix", action="store_true", help="Include phrase-level quick-fixed clean draft in output")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    rules_data = load_rules(Path(args.rules))

    if args.eval:
        sys.exit(run_eval(Path(args.eval), rules_data, negation_window=args.neg_window))

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    elif args.text:
        text = args.text
    else:
        parser.print_help()
        sys.exit(2)

    res = audit_text(text, rules_data, vertical=args.vertical, negation_window=args.neg_window)
    if args.quick_fix:
        res["quick_fixed_text"] = apply_quick_fixes(text, res)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(format_report(text, res, include_quick_fix=args.quick_fix))


if __name__ == "__main__":
    main()
