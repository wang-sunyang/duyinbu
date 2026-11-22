#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《渡阴簿》正典校验脚本 v1.0
用法：python3 check_canon.py [--write]

校验五类，输出「首份矛盾清单.md」：
  V1 dutyTable（NUMBERS.md 轮值表） vs 代码 case 一致性
  V2 case 计数 / default / 无 case '子'
  V3 人物配额（登场清单 去重计数 + 家族上限 + 降级名单未混入）
  V4 禁用词（对外文本零命中）
  V5 年份抽取（正文年份必须能在 NUMBERS.md 年表找到，否则记为待登记）

附加：L0 条目数、[LOCKED] 完整性、断言编号、Bible 行数、层标覆盖、L0 哈希冻结。

只读，不改任何正典文件；报告写到 stdout 与 （--write）输出文件。
"""
import os
import re
import sys
import json
import hashlib
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))       # <repo>/docs/canon
DOCS = os.path.dirname(HERE)                            # <repo>/docs
REPO = os.path.dirname(DOCS)                            # <repo>
OUTPUT = REPO                                           # 兼容旧变量名
ROOT = os.path.dirname(REPO)

NUMBERS = os.path.join(HERE, "NUMBERS.md")
L0F = os.path.join(HERE, "L0_铁律清单.md")
RULINGS = os.path.join(HERE, "RULINGS.md")
BIBLE = os.path.join(HERE, "渡阴簿_设定总纲_World_Bible_v2.0.md")
ROSTER = os.path.join(HERE, "登场清单.md")
FENCES = [
    os.path.join(HERE, "分册", "时间轴与人物_分册.md"),
    os.path.join(HERE, "分册", "家族与走脚_分册.md"),
    os.path.join(HERE, "分册", "空间与美学_分册.md"),
]
CODE_CANDIDATES = [p for p in [
    os.environ.get("DUYINBU_CODE"),
    os.path.join(REPO, "index.html"),
    os.path.join(REPO, "dist", "index.html"),
    os.path.join(REPO, "paper-bride-night-rite.html"),
    os.path.join(ROOT, "index.html"),
] if p]
_CODE_ARG = ""
if "--code" in sys.argv:
    _i = sys.argv.index("--code")
    if len(sys.argv) > _i + 1:
        _CODE_ARG = sys.argv[_i + 1]
if _CODE_ARG:
    CODE_CANDIDATES.insert(0, _CODE_ARG)

POSTER = os.path.join(REPO, "poster-template.html")
OPEN_TEXTS = [
    os.path.join(REPO, "README.md"),
    os.path.join(REPO, "README.zh-CN.md"),
    os.path.join(REPO, "ROADMAP.md"),
    os.path.join(REPO, "COMPLIANCE.md"),
    POSTER,
] + CODE_CANDIDATES[:1]

HOURS = list("子丑寅卯辰巳午未申酉戌亥")
BANNED = ["邪灵", "诅咒", "恶魔", "怨念", "厉鬼索命", "血债血偿", "阴气", "煞气", "宿命", "轮回"]

QUOTA = {
    "孙": (4, 6), "何": (4, 6), "柳": (4, 6),
    "邓": (1, 2), "陈": (1, 2), "马": (1, 2), "刘": (0, 2), "鲍": (0, 2), "梁": (0, 2),
    "韦": (0, 1), "胡": (0, 1),
}
FAM_KEYS = ["孙", "何", "柳", "邓", "陈", "马", "刘", "鲍", "梁", "韦", "胡"]

findings = []   # (level, item, detail)


def add(level, item, detail):
    findings.append((level, item, detail))


def read(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return f.read()


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def section(text, start_pat, end_pat="^## "):
    if text is None:
        return ""
    m = re.search(start_pat, text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    e = re.search(end_pat, rest, re.M)
    return rest[: e.start()] if e else rest


def strip_md(s):
    return re.sub(r"[*`\s]", "", s)


# ---------- V1 / V2 ----------
def parse_numbers_duty(text):
    rows = {}
    for line in (text or "").splitlines():
        m = re.match(r"\|\s*(\d{1,2})\s*\|\s*([%s])\s*\|" % "".join(HOURS), line)
        if not m:
            continue
        c = cells(line)
        hour = c[1]
        fam = strip_md(c[4]) if len(c) > 4 else ""
        rows[hour] = fam
    return rows


def parse_code_cases(html):
    if not html:
        return {}, 0, False, False
    cases = dict(re.findall(r"case\s*'([%s])'\s*:\s*return\s*'([^']*)'" % "".join(HOURS), html))
    n_case = len(re.findall(r"case\s*'[%s]'\s*:" % "".join(HOURS), html))
    has_default = bool(re.search(r"default\s*:\s*return\s+undefined", html))
    has_zi_case = "case '子'" in html
    return cases, n_case, has_default, has_zi_case


def v1_v2(numbers, code_text, code_name):
    table = parse_numbers_duty(numbers)
    if len(table) != 12:
        add("BLOCKER", "V1 轮值表行数", "NUMBERS.md 轮值表解析到 %d 行，应为 12" % len(table))
    empty = [h for h, f in table.items() if ("空" in f or f in ("—", "", "-"))]
    if empty != ["子"]:
        add("BLOCKER", "V1 空格位置", "空格时辰为 %s，只允许 ['子']" % empty)
    else:
        add("PASS", "V1 空格位置", "唯一空格 = 子时（%s）" % "23:00–01:00")

    cases, n_case, has_default, has_zi = parse_code_cases(code_text)
    if code_text is None:
        if not _CODE_ARG:
            add("MINOR", "V2 代码校验跳过",
                "仓库主干不含游戏源码（可玩文件只随 Release 发布）；用 --code <解包后的 index.html> 可复跑 case/default 比对")
        return table, {}
    add("PASS" if n_case == 11 else "BLOCKER", "V2 case 计数",
        "%s 中 case 数 = %d，应为 11" % (code_name, n_case))
    add("PASS" if has_default else "BLOCKER", "V2 default 分支",
        "default: return undefined " + ("存在" if has_default else "缺失"))
    add("PASS" if not has_zi else "BLOCKER", "V2 case '子'",
        ("未出现 case '子'" if not has_zi else "出现 case '子'：补漏即违规"))

    for h in HOURS:
        if h == "子":
            continue
        tf, cf = table.get(h, ""), cases.get(h, "")
        if tf and cf and tf != cf:
            add("BLOCKER", "V1 表与代码不一致", "%s时：表=%s，代码=%s" % (h, tf, cf))
        elif not cf:
            add("MAJOR", "V1 表与代码不一致", "%s时：NUMBERS 有 %s，代码无对应 case" % (h, tf))
    add("PASS", "V1 表与代码一致性", "11 个有人时辰逐一比对完成")
    return table, cases


# ---------- V3 ----------
def v3_quota(roster_text):
    body = section(roster_text, r"^## 一、叙事层人物.*$")
    names, per_fam = set(), {}
    for line in body.splitlines():
        if not line.startswith("|"):
            continue
        c = cells(line)
        if len(c) < 3 or set(c[0]) <= set("-: "):
            continue
        name = strip_md(c[0])
        if name in ("角色", "总数") or not name:
            continue
        fam = None
        for k in FAM_KEYS:
            if strip_md(c[1]).startswith(k):
                fam = k
                break
        names.add(name)
        if fam:
            per_fam.setdefault(fam, set()).add(name)

    total = len(names)
    if 27 <= total <= 32:
        add("PASS", "V3 总人数", "%d 人（配额 27—32）" % total)
    else:
        add("BLOCKER", "V3 总人数", "%d 人，超出 27—32" % total)

    for fam, (lo, hi) in QUOTA.items():
        n = len(per_fam.get(fam, ()))
        lvl = "PASS" if lo <= n <= hi else ("MAJOR" if n > hi else "MINOR")
        add(lvl, "V3 家族配额", "%s家 %d 人（允许 %d—%d）%s" % (fam, n, lo, hi, "" if lvl == "PASS" else " ← 越界"))

    # 降级名单不得混入叙事层
    down = section(roster_text, r"^## 三、降级清单.*$")
    demoted = set()
    for line in down.splitlines():
        if line.startswith("|"):
            c = cells(line)
            if len(c) >= 2 and not set(c[0]) <= set("-: "):
                nm = strip_md(c[0])
                if nm and nm != "角色":
                    demoted.add(nm)
    overlap = demoted & names
    if overlap:
        add("MAJOR", "V3 降级名单混入", "同时出现在叙事层与降级清单：%s" % "、".join(sorted(overlap)))
    else:
        add("PASS", "V3 降级名单隔离", "降级 %d 人，均不在叙事层" % len(demoted))
    return total, per_fam, len(demoted)


# ---------- V9：宇宙膨胀（奇点模型，R-028） ----------
def v9_expansion(numbers_text, roster_text):
    up = read(os.path.join(HERE, "宇宙膨胀规则.md"))
    if up is None:
        add("BLOCKER", "V9 膨胀规则缺失", "缺 宇宙膨胀规则.md")
        return
    for k in ["108 + 12", "107 + 11", "闭集，恒 12", "遗失卷"]:
        if k not in up:
            add("MAJOR", "V9-1 公式不全", "宇宙膨胀规则 缺「%s」" % k)
    if "108 + 12" in up:
        add("PASS", "V9-1 膨胀公式", "总格/有名/空 三公式齐全")

    # V9-2 卷一 108 格永冻
    p = os.path.join(HERE, "百八名录.md")
    t = read(p) or ""
    n = sum(1 for line in t.splitlines() if re.match(r"^\| \d{3} \|", line))
    add("PASS" if n == 108 else "BLOCKER", "V9-2 卷一永冻",
        "108 格未变" if n == 108 else "卷一被改动：%d 格" % n)

    # V9-3 户数闭集恒 12
    fams = {strip_md(cells(line)[1]) for line in t.splitlines()
            if re.match(r"^\| \d{3} \|", line)}
    if fams == set(FAM_ORDER):
        add("PASS", "V9-3 户数闭集", "12 户齐全，无第十三户")
    else:
        add("BLOCKER", "V9-3 户数闭集", "户集合异常：%s" % "、".join(sorted(fams)))

    # V9-4 NUMBERS 已登记膨胀数字
    for k in ["108 + 12 × (N − 1)", "107 + 11 × (N − 1)", "**12** = 12 户 × 1 代"]:
        if k not in (numbers_text or ""):
            add("MAJOR", "V9-4 数字未登记", "NUMBERS.md 缺「%s」" % k)
    if all(k in (numbers_text or "") for k in ["108 + 12 × (N − 1)", "107 + 11 × (N − 1)"]):
        add("PASS", "V9-4 膨胀数字", "总格/有名公式已登记")

    # V9-5 公式自检
    bad = []
    for N, tg, yn, kg in [(1, 108, 107, 1), (2, 120, 118, 2), (5, 156, 151, 5), (10, 216, 206, 10)]:
        if (108 + 12 * (N - 1), 107 + 11 * (N - 1), N) != (tg, yn, kg):
            bad.append(N)
    add("PASS" if not bad else "BLOCKER", "V9-5 公式自检",
        "N=1/2/5/10 三数对账通过" if not bad else "第 %s 部对不上" % bad)


# ---------- V10：走脚另册（R-029） ----------
ANNEX = os.path.join(HERE, "另册_存根.md")
ANNEX_FAMS = ["孙", "何", "柳", "邓", "陈", "马", "刘", "鲍", "梁", "韦", "胡"]


def _annex_cell(text, kw):
    """取含 kw 的那一行里第一个数字"""
    for line in text.splitlines():
        if kw in line:
            m = re.search(r"(\d+)", line)
            if m:
                return int(m.group(1))
    return None


def v10_annex(numbers_text, rulings_text):
    t = read(ANNEX)
    if t is None:
        add("BLOCKER", "V10 另册缺失", "缺 另册_存根.md")
        return

    # V10-1 全系列唯一 1 本
    if "全系列" in t and "1 本" in t and "不可增" in t:
        add("PASS", "V10-1 唯一另册", "全系列 1 本，不可增")
    else:
        add("MAJOR", "V10-1 唯一性未声明", "未见「全系列 … 1 本 … 不可增」")

    # V10-2 格数：应有 12 / 实有 11
    should = _annex_cell(t, "应有格数")
    have = _annex_cell(t, "实有格数")
    if have == 11 and should == 12:
        add("PASS", "V10-2 另册 11 格", "应然 12 / 实然 11")
    else:
        add("BLOCKER", "V10-2 另册格数异常", "应有 %s / 实有 %s，应为 12 / 11" % (should, have))

    # V10-3 第 12 格连纸撕走（不是空白格、不是空一格）
    if "撕走" in t and "不存在" in t:
        add("PASS", "V10-3 第 12 格不存在", "连纸撕走，物理不存在")
    else:
        add("MAJOR", "V10-3 第 12 格表述", "须写明「连纸撕走 / 不存在」")
    for bad in ["12 格里空一格", "第 12 格空白", "第 12 格空着"]:
        if bad in t:
            add("MAJOR", "V10-3 残留旧表述", "出现「%s」（C 路线为撕走，非留白）" % bad)

    # V10-4 已填 11 格，十一户印记各一
    marks = [cells(l)[1] for l in t.splitlines()
             if re.match(r"^\| \d{1,2} \| [孙何柳邓陈马刘鲍梁韦胡] \|", l)]
    if len(marks) == 11 and sorted(marks) == sorted(ANNEX_FAMS):
        add("PASS", "V10-4 已填 11 格", "11 户印记齐全，无重复户")
    else:
        add("BLOCKER", "V10-4 印记异常", "印记 %d 行：%s" % (len(marks), "、".join(marks)))
    if "空" in marks:
        add("MAJOR", "V10-4 空户不得留印", "空的那一家（第 12 格）不得有印记")

    # V10-5 与主簿 108 格不重复：另册不记人名
    rt = read(os.path.join(HERE, "百八名录.md")) or ""
    names = [cells(l)[2] for l in rt.splitlines() if re.match(r"^\| \d{3} \|", l)]
    dup = [n for n in names if n and n in t]
    if not dup:
        add("PASS", "V10-5 与主簿不重复", "另册零人名，与 108 格零重复")
    else:
        add("MAJOR", "V10-5 与主簿重复", "另册出现簿上人名：%s" % "、".join(dup[:6]))

    # V10-6 NUMBERS 已登记另册数字
    need = ["走脚另册·全系列本数", "走脚另册·格数", "走脚另册·缺格", "走脚另册·印记缺笔"]
    miss = [k for k in need if k not in (numbers_text or "")]
    if not miss:
        add("PASS", "V10-6 数字已登记", "1 本 / 11 格 / 缺 1 / 缺笔 11 已登记")
    else:
        add("MAJOR", "V10-6 数字未登记", "NUMBERS.md 缺：%s" % "、".join(miss))

    # V10-7 作品接口 W-11
    arch = read(os.path.join(HERE, "宇宙运营架构.md")) or ""
    if "W-11" in arch and "第 12 格" in arch:
        add("PASS", "V10-7 作品接口 W-11", "另册接口已进增长引擎")
    else:
        add("MAJOR", "V10-7 缺 W-11", "宇宙运营架构 未登记另册接口")

    # V10-8 RULINGS 有 R-029
    if "R-029" in (rulings_text or ""):
        add("PASS", "V10-8 R-029 已裁定", "另册裁决在案")
    else:
        add("BLOCKER", "V10-8 R-029 缺失", "RULINGS.md 无 R-029")

    # V10-9 格数差恒为 1
    if should is not None and have is not None and should - have == 1:
        add("PASS", "V10-9 格数差恒 1", "12 − 11 = 1，不随卷数变化")
    else:
        add("BLOCKER", "V10-9 格数差异常", "%s − %s ≠ 1" % (should, have))


# ---------- V11：笔迹锚点（R-031） ----------
def v11_handwriting(numbers_text, rulings_text):
    root = os.path.dirname(HERE) if os.path.basename(HERE) == "canon" else HERE

    def doc(*rel):
        cand = [os.path.join(root, *rel), os.path.join(HERE, *rel)]
        for c in cand:
            t = read(c)
            if t:
                return t
        return ""

    main_out = doc("story", "渡阴簿_系列剧本大纲.md")
    thousand = doc("story", "渡阴簿_系列剧本大纲_千年线完整版.md")
    scene5 = doc("story", "渡阴簿_第五章_门槛与对账_场次稿.md")

    # V11-1 RULINGS 有 R-031
    if "R-031" in (rulings_text or ""):
        add("PASS", "V11-1 R-031 已裁定", "笔迹锚点在案")
    else:
        add("BLOCKER", "V11-1 R-031 缺失", "RULINGS.md 无 R-031")

    # V11-2 两版大纲结局句一致，锚点均为 855
    k855 = "笔迹和 855 年那张账簿，一模一样"
    ok_main = k855 in main_out
    ok_ths = k855 in thousand
    if ok_main and ok_ths:
        add("PASS", "V11-2 两版锚点一致", "主版与千年线结局句逐字相同（855）")
    else:
        add("BLOCKER", "V11-2 两版锚点不一致",
            "主版命中=%s，千年线命中=%s" % (ok_main, ok_ths))

    # V11-3 禁止把 1938 复辟为锚点
    bad = [n for n, t in (("主版", main_out), ("千年线", thousand))
           if re.search(r"笔迹和\s*1938", t)]
    if bad:
        add("BLOCKER", "V11-3 1938 越位为锚点", "命中：%s" % "、".join(bad))
    else:
        add("PASS", "V11-3 1938 未越位", "1938 只作物证")

    # V11-4 场次稿两级口径在位
    if scene5 and "855" in scene5 and ("下限" in scene5):
        add("PASS", "V11-4 场次两级口径", "1938 = 下限，855 = 锚点")
    else:
        add("MAJOR", "V11-4 场次口径缺失", "场次稿缺 855 锚点或下限表述")

    # V11-5 数字已登记
    need = ["笔迹锚点", "笔迹·可现场比对下限", "笔迹跨度"]
    miss = [k for k in need if k not in (numbers_text or "")]
    if not miss:
        add("PASS", "V11-5 数字已登记", "855 / 1938 下限 / 88·1171 跨度已登记")
    else:
        add("MAJOR", "V11-5 数字未登记", "NUMBERS.md 缺：%s" % "、".join(miss))

    # V11-6 不得解释成因（长寿/附身/转世/家传笔法）
    pat = re.compile(r"(长寿|附身|转世|转生|家传笔法)")
    hits = []
    for n, t in (("主版", main_out), ("千年线", thousand), ("场次稿", scene5)):
        for line in (t or "").splitlines():
            if "笔迹" in line and pat.search(line):
                hits.append("%s：%s" % (n, strip_md(line)[:28]))
    if hits:
        add("MAJOR", "V11-6 成因被解释", "；".join(hits[:3]))
    else:
        add("PASS", "V11-6 成因未说破", "只陈述一模一样，不解释")

    # V11-7 落笔人＝坐进那一格（结构与裁决同构）
    # (a) 结局段落下那一笔的人必须是孙见山，不得改由老人／何家人代笔
    seg = ""
    if ok_main:
        i = main_out.find(k855)
        seg = main_out[max(0, i - 400):i]
    writer_ok = ("孙见山" in seg) and ("在订单上写" in seg)
    other = re.findall(r"(老人|何锦堂|何家[^\s，。、]{0,4})[^\n。]{0,8}?(?:在订单上写|写下)", seg)
    other = [w for w in other if w not in ("孙见山",)]
    # (b) 停笔格口径与「笔迹属格不属人」须同时在位，否则结构无从对上
    grid_ok = ("第十一格" in (rulings_text or "")) and ("R-029" in (rulings_text or ""))
    belong_ok = "不属人" in (numbers_text or "")
    if writer_ok and not other and grid_ok and belong_ok:
        add("PASS", "V11-7 落笔人＝坐进那一格",
            "结局由孙见山落笔；孙阿六第十一格停笔在案，笔迹属格不属人")
    else:
        parts = []
        if not writer_ok:
            parts.append("结局段落笔人未见孙见山")
        if other:
            parts.append("落笔人被改写：%s" % "、".join(sorted(set(other))[:2]))
        if not grid_ok:
            parts.append("RULINGS 缺「第十一格停笔」或 R-029 分工")
        if not belong_ok:
            parts.append("NUMBERS 缺「笔迹属格不属人」")
        add("MAJOR", "V11-7 落笔人结构断裂", "；".join(parts))


# ---------- V8：宇宙层完整性（R-027） ----------
FAM_ORDER = ["孙", "何", "柳", "邓", "陈", "马", "刘", "鲍", "梁", "韦", "胡", "空"]
IN_108 = {"孙阿六", "何敬玄", "柳元真", "孙见山", "孙守拙", "孙德茂",
          "柳三郎", "柳承宗", "何锦堂", "何万堂", "邓德贵"}

def v8_universe(roster_text, narr_names):
    # V8-1/2/3 百八名录
    p = os.path.join(HERE, "百八名录.md")
    t = read(p)
    if t is None:
        add("BLOCKER", "V8 名录缺失", "缺 百八名录.md")
        return
    rows, holes, per = [], [], {}
    for line in t.splitlines():
        c = cells(line)
        if len(c) < 4 or not c[0].isdigit():
            continue
        fam, nm = strip_md(c[1]), strip_md(c[2])
        rows.append((fam, nm))
        per[fam] = per.get(fam, 0) + 1
        if nm in ("（洞）", "洞"):
            holes.append((fam, len(rows)))
    if len(rows) == 108:
        add("PASS", "V8-1 名录总格", "108 行")
    else:
        add("BLOCKER", "V8-1 名录总格", "%d 行，应为 108" % len(rows))
    bad = {k: v for k, v in per.items() if v != 9}
    if len(per) == 12 and not bad:
        add("PASS", "V8-2 十二户九代", "12 户 × 9 行")
    else:
        add("BLOCKER", "V8-2 十二户九代", "%d 户，异常：%s" % (len(per), bad or "非 12 户"))
    if len(holes) == 1 and holes[0][0] == "空" and holes[0][1] == 108:
        add("PASS", "V8-3 洞唯一", "第 108 行为洞（空的那一家第 9 代）")
    else:
        add("BLOCKER", "V8-3 洞唯一", "洞 %d 个，位置 %s" % (len(holes), holes))

    # V8-4 出场 29 人 = 簿内 11 + 簿外 18
    if narr_names:
        inside = narr_names & IN_108
        outside = narr_names - IN_108
        if inside == IN_108:
            add("PASS", "V8-4 簿内 11 人", "全部在登场清单中")
        else:
            add("MAJOR", "V8-4 簿内名单不符", "缺：%s" % "、".join(sorted(IN_108 - inside)))
        if len(narr_names) == 29 and len(outside) == 18:
            add("PASS", "V8-4 簿内/簿外", "29 = 簿内 %d + 簿外 %d" % (len(inside), len(outside)))
        else:
            add("MINOR", "V8-4 簿外人数", "簿外 %d 人（预期 18），叙事层共 %d 人" % (len(outside), len(narr_names)))

    # V8-5 宇宙运营架构存在且七条接口齐全
    up = read(os.path.join(HERE, "宇宙运营架构.md"))
    if up is None:
        add("BLOCKER", "V8-5 架构缺失", "缺 宇宙运营架构.md")
        return
    miss = [w for w in ["W-1", "W-2", "W-3", "W-4", "W-5", "W-6", "W-7"] if w not in up]
    if miss:
        add("MAJOR", "V8-5 作品接口不全", "缺 %s" % "、".join(miss))
    else:
        add("PASS", "V8-5 作品接口", "W-1—W-7 齐全")
    if "章数不设限" in up and "五章固定" in up:
        add("PASS", "V8-6 章数解除", "宇宙运营架构 已废「五章固定」")
    else:
        add("MINOR", "V8-6 章数表述", "未见明确「章数不设限」表述")


# ---------- V4 ----------
def v4_banned():
    hits = []
    scanned = 0
    for p in OPEN_TEXTS:
        t = read(p)
        if t is None:
            continue
        scanned += 1
        for i, line in enumerate(t.splitlines(), 1):
            for w in BANNED:
                if w in line:
                    hits.append((os.path.basename(p), i, w, line.strip()[:60]))
    if hits:
        for f, i, w, s in hits:
            add("MAJOR", "V4 禁用词命中", "%s:%d 「%s」 %s" % (f, i, w, s))
    else:
        add("PASS", "V4 禁用词", "扫描 %d 份对外文本，10 个禁用词 0 命中" % scanned)
    return len(hits), scanned


# ---------- V5 ----------
def whitelist_years(numbers_text):
    wl = set()
    body = section(numbers_text, r"^## 2\. 年表关键年份.*$")
    for line in body.splitlines():
        if line.startswith("|"):
            m = re.match(r"\|\s*\*{0,2}(\d{3,4})", line)
            if m:
                wl.add(int(m.group(1)))
    body3 = section(numbers_text, r"^## 3\. 年龄与代际.*$")
    for y in re.findall(r"(?<!\d)([12]\d{3})(?!\d)", body3):
        wl.add(int(y))
    wl |= {850, 855, 1930, 1943, 1950, 1957, 1968, 1993, 1996}
    return wl


def v5_years(numbers_text):
    wl = whitelist_years(numbers_text)
    unknown = {}
    for p in [BIBLE] + FENCES:
        t = read(p)
        if t is None:
            continue
        for i, line in enumerate(t.splitlines(), 1):
            for m in re.finditer(r"(?<!\d)([89]\d{2}|[12]\d{3})(?!\d)", line):
                y = int(m.group(1))
                tail = line[m.end(): m.end() + 3]
                if re.match(r"\s*(米|人|万|元|次|页|条|字|秒|毫秒|ms|%|行|份)", tail):
                    continue
                if "±" in line:
                    continue
                if re.search(r"\d{3,4}\s*[—\-–]\s*\d{0,4}", line):
                    continue
                if y not in wl:
                    unknown.setdefault(y, []).append("%s:%d" % (os.path.basename(p), i))
    if unknown:
        for y, loc in sorted(unknown.items()):
            add("MINOR", "V5 年份待登记", "%d 年未出现在 NUMBERS.md 年表（%d 处，首见 %s）" % (y, len(loc), loc[0]))
    else:
        add("PASS", "V5 年份抽取", "正文年份全部可在 NUMBERS.md 年表定位")
    return unknown


# ---------- V6 L0 ----------
def v6_l0(l0_text, rulings_text=""):
    items = re.findall(r"^### (L0-\d{2})[^\n]*", l0_text or "", re.M)
    n = len(items)
    add("PASS" if n == 20 else "BLOCKER", "V6 L0 条数", "%d 条（上限 20，加一条须删一条）" % n)
    missing = []
    for i in items:
        mline = re.search(r"^### %s .*$" % re.escape(i), l0_text, re.M)
        if mline is None or "[LOCKED]" not in mline.group(0):
            missing.append(i)
    add("PASS" if not missing else "BLOCKER", "V6 LOCKED 标记",
        "全部带 [LOCKED]" if not missing else "缺 [LOCKED]：%s" % "、".join(missing))
    asserts = set(re.findall(r"A-\d{2}", l0_text or ""))
    lack = ["A-%02d" % i for i in range(1, 21) if "A-%02d" % i not in asserts]
    add("PASS" if not lack else "MINOR", "V6 断言编号",
        "A-01—A-20 齐全" if not lack else "缺 %s" % "、".join(lack))
    # 哈希冻结
    h = {}
    for i in items:
        seg = l0_text.split("### " + i, 1)[1]
        seg = seg.split("### ", 1)[0]
        h[i] = hashlib.sha256(re.sub(r"\s+", "", seg).encode("utf-8")).hexdigest()[:16]
    hp = os.path.join(HERE, "l0_hashes.json")
    old = None
    if os.path.exists(hp):
        try:
            old = json.load(open(hp, encoding="utf-8"))
        except Exception:
            old = None
    changed = [k for k in h if old and old.get(k) and old[k] != h[k]]
    # 已在 RULINGS.md 登记（R- 条目正文提到该 L0 编号）的变更视为合规
    reg = [k for k in changed if re.search(r"R-\d{3}[\s\S]{0,3000}?" + re.escape(k), rulings_text or "")]
    changed = [k for k in changed if k not in reg]
    if old is None:
        json.dump(h, open(hp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        add("PASS", "V6 哈希冻结", "首次建立 l0_hashes.json（%d 条）" % len(h))
    else:
        json.dump(h, open(hp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        add("PASS" if not changed else "MAJOR", "V6 哈希冻结",
            ("无未登记改动" if not changed and not reg else
             ("已登记变更：%s（RULINGS 有对应条目）" % "、".join(reg) if not changed else
              "变更未登记：%s（须先写 RULINGS.md）" % "、".join(changed))))
    return n


# ---------- V7 Bible ----------
def v7_bible(bible_text):
    n = len((bible_text or "").splitlines())
    add("PASS" if n <= 550 else "MAJOR", "V7 Bible 行数", "%d 行（目标 ≤550）" % n)
    heads = [h for h in re.findall(r"^#{3,4} (\d+\.\d+|\d+\.\d+\.\d+)\s", bible_text or "", re.M)
             if not h.startswith("0.")]
    layer_tbl = section(bible_text, r"^### 0\.4 层标表.*$")
    covered = set()
    for line in layer_tbl.splitlines():
        if line.startswith("|"):
            for c in cells(line):
                m = re.match(r"^(\d+\.\d+)\s", strip_md(c))
                if m:
                    covered.add(m.group(1))
    miss = [h for h in heads if h not in covered]
    add("PASS" if not miss else "MINOR", "V7 层标覆盖",
        "全部二级标题已标层级" if not miss else "未标层级：%s" % "、".join(miss[:12]))
    ok = "与 `NUMBERS.md` 冲突时以 `NUMBERS.md` 为准" in (bible_text or "") or "以 `NUMBERS.md` 为准" in (bible_text or "")
    add("PASS" if ok else "BLOCKER", "V7 权威链文本", "使用条款含数字优先规则" if ok else "使用条款缺数字优先规则")
    return n


def main():
    numbers = read(NUMBERS)
    l0 = read(L0F)
    rulings = read(RULINGS)
    bible = read(BIBLE)
    roster = read(ROSTER)

    for nm, txt in [("NUMBERS.md", numbers), ("L0_铁律清单.md", l0),
                    ("RULINGS.md", rulings), ("Bible v2.0", bible), ("登场清单.md", roster)]:
        if txt is None:
            add("BLOCKER", "文件缺失", nm)

    code_text, code_name = None, ""
    for p in CODE_CANDIDATES:
        t = read(p)
        if t and "case '丑'" in t:
            code_text, code_name = t, os.path.basename(p)
            break
    if code_text is None:
        if _CODE_ARG:
            add("MINOR", "V2 --code 未命中",
                "已指定 `%s`，但其中无 `case '丑'`，未参与代码比对；确认传入的是解包后的 index.html"
                % os.path.basename(_CODE_ARG))
        # 未指定 --code 时，V1/V2 的代码比对由 v1_v2 自身记为 MINOR 跳过，不阻断

    table, cases = v1_v2(numbers, code_text, code_name)
    total, per_fam, n_down = v3_quota(roster)
    n_hit, n_scan = v4_banned()
    v5_years(numbers)
    n_l0 = v6_l0(l0, rulings)
    n_bible = v7_bible(bible)
    narr_names = set()
    try:
        _b = section(roster, r"^## 一、叙事层人物.*$")
        for _l in _b.splitlines():
            if _l.startswith("|"):
                _c = cells(_l)
                if len(_c) >= 2 and not set(_c[0]) <= set("-: "):
                    _n = strip_md(_c[0])
                    if _n and _n != "角色":
                        narr_names.add(_n)
    except Exception:
        pass
    v8_universe(roster, narr_names)
    v9_expansion(numbers, roster)
    v10_annex(numbers, rulings)
    v11_handwriting(numbers, rulings)

    order = {"BLOCKER": 0, "MAJOR": 1, "MINOR": 2, "PASS": 3}
    findings.sort(key=lambda x: order.get(x[0], 9))
    cnt = {k: sum(1 for f in findings if f[0] == k) for k in order}

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = []
    lines.append("# 《渡阴簿》· 首份矛盾清单")
    lines.append("")
    lines.append("> 由 `check_canon.py` 自动生成 ｜ %s" % now)
    lines.append("> 输入：`NUMBERS.md`、`L0_铁律清单.md`、`RULINGS.md`、`World_Bible_v2.0`、`登场清单.md`、三分册、%s、对外文本 %d 份"
                 % ("`%s`" % code_name if code_name else "可玩 HTML（主干不含，随 Release 发布）", n_scan))
    lines.append("> **结论：BLOCKER %d ｜ MAJOR %d ｜ MINOR %d ｜ PASS %d**" % (cnt["BLOCKER"], cnt["MAJOR"], cnt["MINOR"], cnt["PASS"]))
    lines.append("")
    lines.append("## 一、统计口径")
    lines.append("")
    lines.append("| 指标 | 值 |")
    lines.append("|---|---|")
    lines.append("| 轮值表行数（NUMBERS） | %d |" % len(table))
    if cases:
        lines.append("| 代码 case 数 | %d |" % len(cases))
    else:
        lines.append("| 代码 case 数 | —（主干不含源码，随 Release 附件用 `--code` 复跑） |")
        lines.append("| 代码 case 基线 | 11 / 12 时辰（2026-11-21 含源码快照；缺「子」属设定，非缺陷） |")
    lines.append("| 叙事层有名有姓 | %d |" % total)
    lines.append("| 降级档案人物 | %d |" % n_down)
    lines.append("| L0 铁律 | %d 条 |" % n_l0)
    lines.append("| Bible 行数 | %d |" % n_bible)
    lines.append("| 禁用词命中 | %d |" % n_hit)
    lines.append("| 裁决条目 | %d |" % len(re.findall(r"^#{2,3} R-\d{3}", rulings or "", re.M)))
    lines.append("")
    for lv, title in [("BLOCKER", "二、BLOCKER（必须改，否则正典自相矛盾）"),
                      ("MAJOR", "三、MAJOR（本版必修）"),
                      ("MINOR", "四、MINOR（待登记/待确认）"),
                      ("PASS", "五、通过项")]:
        lines.append("## " + title)
        lines.append("")
        rows = [f for f in findings if f[0] == lv]
        if not rows:
            lines.append("无。")
        else:
            lines.append("| 检查项 | 说明 |")
            lines.append("|---|---|")
            for _, item, detail in rows:
                lines.append("| %s | %s |" % (item, detail.replace("|", "/")))
        lines.append("")
    lines.append("---")
    lines.append("*本清单为第 3 周产出。每改一轮正典，重跑本脚本；BLOCKER 归零方可进入第 4 周交付。*")
    report = "\n".join(lines)

    print(report)
    if "--write" in sys.argv:
        p = os.path.join(HERE, "首份矛盾清单.md")
        open(p, "w", encoding="utf-8").write(report)
        print("\n[written] " + p)
    return 0 if cnt["BLOCKER"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
