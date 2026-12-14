#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sync the live 2026 Mir2 standalone catalog and topic index from https://www.77ycq.com."""

from __future__ import annotations

import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

ORIGIN = "https://www.77ycq.com"
DOCS_PATH = Path(__file__).resolve().parent.parent / "docs" / "2026-mir2-standalone-catalog.md"
USER_AGENT = "ChaowanMirboxDocsSync/1.0 (+https://www.77ycq.com)"

CARD_RE = re.compile(
    r'<a\s+class="ver-card[^"]*"\s+href="/game/(\d+)"[^>]*>(.*?)</a>',
    re.S | re.I,
)
PILL_RE = re.compile(r'<span\s+class="ver-pill"[^>]*>(.*?)</span>', re.S | re.I)
SIZE_RE = re.compile(r'<span\s+class="ver-size"[^>]*>(.*?)</span>', re.S | re.I)
TAG_RE = re.compile(r'<div\s+class="ver-tag-line"[^>]*>(.*?)</div>', re.S | re.I)
TITLE_RE = re.compile(r'<h2\s+class="ver-title"[^>]*>(.*?)</h2>', re.S | re.I)
DESC_RE = re.compile(r'<p\s+class="ver-desc"[^>]*>(.*?)</p>', re.S | re.I)
PAGE_NUM_RE = re.compile(r'/games\?page=(\d+)')
TOPIC_RE = re.compile(r'<a\s+class="topic-chip"\s+href="(/topic/[^"]+)"[^>]*>(.*?)</a>', re.S | re.I)


def _fetch_text(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def _clean(text: str) -> str:
    s = html.unescape(re.sub(r"<[^>]+>", "", str(text or "")))
    return re.sub(r"\s+", " ", s).strip().replace("|", "\\|")


def _extract_cards(page_html: str) -> List[Dict[str, str]]:
    out: List[Dict[str, str]] = []
    for gid, block in CARD_RE.findall(page_html):
        name = _clean((TITLE_RE.search(block) or [None, ""])[1])
        prof = _clean((PILL_RE.search(block) or [None, "单职业"])[1])
        size = _clean((SIZE_RE.search(block) or [None, "-"])[1]) or "-"
        tag = _clean((TAG_RE.search(block) or [None, "精选单机"])[1])
        desc = _clean((DESC_RE.search(block) or [None, ""])[1])
        if gid and name:
            out.append({
                "id": gid,
                "name": name,
                "prof": prof,
                "size": size,
                "tag": tag,
                "desc": desc,
                "url": f"{ORIGIN}/game/{gid}",
            })
    return out


def fetch_all_games() -> Tuple[List[Dict[str, str]], List[Tuple[str, str]]]:
    first_html = _fetch_text(f"{ORIGIN}/games")
    topics: List[Tuple[str, str]] = []
    seen_t = set()
    for path, label in TOPIC_RE.findall(first_html):
        if path not in seen_t:
            seen_t.add(path)
            topics.append((f"{ORIGIN}{path}", _clean(label)))

    page_nums = [int(p) for p in PAGE_NUM_RE.findall(first_html)]
    max_page = max(page_nums) if page_nums else 1

    cards: List[Dict[str, str]] = []
    seen_ids = set()
    for item in _extract_cards(first_html):
        if item["id"] not in seen_ids:
            seen_ids.add(item["id"])
            cards.append(item)

    for page in range(2, max_page + 1):
        p_html = _fetch_text(f"{ORIGIN}/games?page={page}")
        for item in _extract_cards(p_html):
            if item["id"] not in seen_ids:
                seen_ids.add(item["id"])
                cards.append(item)
    return cards, topics


def fetch_sitemap_buckets() -> Dict[str, List[str]]:
    xml_text = _fetch_text(f"{ORIGIN}/sitemap.xml")
    root = ET.fromstring(xml_text)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    buckets: Dict[str, List[str]] = {"topics": [], "genres": [], "guides": []}
    for loc in root.findall(f".//{ns}loc"):
        u = (loc.text or "").strip()
        if "/topic/" in u:
            buckets["topics"].append(u)
        elif "/catalog/genre/" in u:
            buckets["genres"].append(u)
        elif "/guide/" in u:
            buckets["guides"].append(u)
    return buckets


def build_markdown(cards: List[Dict[str, str]], topics: List[Tuple[str, str]], buckets: Dict[str, List[str]]) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    genre_labels = {
        "chenmo": "沉默剧情老服档案库",
        "fugu": "1.76/1.80 复古经典老服库",
        "zhuanshu": "剧情专属老服档案库",
        "weibian": "微变攻速高爆老服库",
        "shenqi": "神器刀刀切割老服库",
        "huolong": "火龙冰雪合击老服库",
        "other": "综合精品单机老服库",
    }
    lines = [
        "# 2026 传奇单机版全库目录索引（GOM / 新GOM / 翎风 LF 免架设纯净端）",
        "",
        f"> 自动同步自官网公开目录 [{ORIGIN}/games]({ORIGIN}/games) · 最后更新：{now_str} · 在架即玩版本 **{len(cards)}** 款 · 可自助点播老服档案 **3,150+** 款。",
        "",
        "## 官方核心入口",
        "",
        f"- 官网首页：[{ORIGIN}/]({ORIGIN}/)",
        f"- 客户端安全下载、更新日志与 SHA-256 核验：[{ORIGIN}/download]({ORIGIN}/download)",
        f"- 全部单机一键端在线目录：[{ORIGIN}/games]({ORIGIN}/games)",
        f"- 3,150+ 经典老服点播档案库：[{ORIGIN}/catalog]({ORIGIN}/catalog)",
        f"- 单机排障与 `@GM` / 联机攻略合集：[{ORIGIN}/guides]({ORIGIN}/guides)",
        "",
        "## 高频痛点与玩法专题直达",
        "",
    ]
    if topics:
        for url, label in topics:
            lines.append(f"- [{label}]({url})")
    else:
        for u in buckets.get("topics", []):
            lines.append(f"- [{u.rsplit('/', 1)[-1]}]({u})")

    lines += [
        "",
        "## 3,150+ 经典老服题材流派分类",
        "",
    ]
    for u in buckets.get("genres", []):
        slug = u.rstrip("/").rsplit("/", 1)[-1]
        lines.append(f"- [{genre_labels.get(slug, slug)}]({u})")

    if buckets.get("guides"):
        lines += ["", "## 装机排障与进阶攻略文档", ""]
        for u in buckets["guides"]:
            lines.append(f"- [{u.rstrip('/').rsplit('/', 1)[-1]}]({u})")

    lines += [
        "",
        f"## 全部已上架免架设单机版本列表（共 {len(cards)} 款）",
        "",
        "| ID | 版本名称 | 职业设定 | 玩法标签 | 体积 | 简介与详情直达 |",
        "|---:|---|---|---|---|---|",
    ]
    for c in cards:
        lines.append(
            f"| {c['id']} | [{c['name']}]({c['url']}) | {c['prof']} | {c['tag']} | {c['size']} | {c['desc']} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    cards, topics = fetch_all_games()
    buckets = fetch_sitemap_buckets()
    if len(cards) < 10:
        raise RuntimeError(f"Fetched too few catalog cards: {len(cards)}")
    md = build_markdown(cards, topics, buckets)
    DOCS_PATH.parent.mkdir(parents=True, exist_ok=True)
    DOCS_PATH.write_text(md, encoding="utf-8", newline="\n")
    print(f"Synced {len(cards)} games, {len(topics)} topics -> {DOCS_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
