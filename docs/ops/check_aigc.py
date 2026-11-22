#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_aigc.py — AIGC 标识自检

校验四件事，全过退出码 0，任一不过退出码 1：
  C-1 全仓库不存在伪编码 001191440300708461136T1XGW3
  C-2 不存在 YAML/front-matter 形式的 AIGC 结构化头
  C-3 非豁免 Markdown 文末含可见标识
  C-4 法律文本不含 AI 标识

用法:
    python3 docs/ops/check_aigc.py            # 以本文件所在仓库为根
    python3 docs/ops/check_aigc.py --root .   # 指定仓库根
"""

import argparse
import os
import re
import sys

FAKE_CODES = ("0011914403" + "00708461136T1XGW3",)  # 拼接，避免本文件自我命中
HEAD_RE = re.compile(r"\A---\n(?:[A-Za-z][\w-]*:.*\n)+---\n")
HEAD_AIGC_RE = re.compile(r"\AAIGC:\n", re.M)
VISIBLE_MARKS = ("AI 生成", "AI 辅助", "AI 起草", "AI 生成初稿", "AI 参与",
                  "Drafted with AI assistance", "drafted with AI assistance", "AI-assisted")
AI_WORDS = ("AI 生成", "AI 辅助", "AIGC", "人工智能生成")

# AIGC.md 是声明页本身；legacy 旧稿正文冻结；法律文本不应被标
EXEMPT_NAMES = {"AIGC.md"}
LEGAL_NAMES = {"LICENSE", "LICENSE-SCOPE.md", "THIRD_PARTY_NOTICES.md"}
SKIP_DIRS = {".git", "node_modules", ".github"}


def is_legal(rel):
    return rel.rsplit("/", 1)[-1] in LEGAL_NAMES


def is_exempt(rel):
    if rel.rsplit("/", 1)[-1] in EXEMPT_NAMES:
        return True
    if rel.startswith("docs/legacy/"):
        return True
    return False


def walk_md(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.lower().endswith((".md", ".markdown")):
                full = os.path.join(dirpath, name)
                yield os.path.relpath(full, root).replace(os.sep, "/"), full


def walk_all(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            full = os.path.join(dirpath, name)
            yield os.path.relpath(full, root).replace(os.sep, "/"), full


def is_yaml_aigc_head(text):
    """文件以 --- 开头，且首个 --- 块内出现 AIGC: 键，即视为 YAML 伪头。"""
    if not text.startswith("---"):
        return False
    end = text.find("\n---", 3)
    if end == -1:
        return False
    return re.search(r"^AIGC:\s*$", text[:end], re.M) is not None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    args = ap.parse_args()
    root = os.path.abspath(args.root)

    fail = {"C-1": [], "C-2": [], "C-3": [], "C-4": []}
    checked = 0

    for rel, full in walk_all(root):
        try:
            text = open(full, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        if rel.rsplit("/", 1)[-1] in EXEMPT_NAMES or rel.endswith("check_aigc.py"):
            continue
        for code in FAKE_CODES:
            if code in text:
                fail["C-1"].append(rel)
                break

    for rel, full in walk_md(root):
        checked += 1
        text = open(full, encoding="utf-8").read()

        if is_yaml_aigc_head(text):
            fail["C-2"].append(rel)

        if is_legal(rel) or is_exempt(rel):
            continue

        tail = text[-400:]
        if not any(mark in tail for mark in VISIBLE_MARKS):
            fail["C-3"].append(rel)

    for rel in LEGAL_NAMES:
        full = os.path.join(root, rel)
        if not os.path.exists(full):
            continue
        text = open(full, encoding="utf-8", errors="ignore").read()
        if any(w in text for w in AI_WORDS):
            fail["C-4"].append(rel)

    print("=" * 56)
    print("AIGC 标识自检 · %s" % root)
    print("=" * 56)
    titles = {
        "C-1": "无伪编码",
        "C-2": "无 YAML 伪头",
        "C-3": "文末可见标识",
        "C-4": "法律文本未被标",
    }
    ok = True
    for key in ("C-1", "C-2", "C-3", "C-4"):
        bad = fail[key]
        if bad:
            ok = False
            print("[FAIL] %s %s · %d 项" % (key, titles[key], len(bad)))
            for r in sorted(bad):
                print("       - %s" % r)
        else:
            print("[ OK ] %s %s" % (key, titles[key]))

    print("-" * 56)
    print("扫描 Markdown: %d 篇 · 结论: %s" % (checked, "PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
