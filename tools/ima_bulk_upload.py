#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量把 pdf/ 下的 PDF 上传到 ima 知识库（走 WorkBuddy 本地 MCP 代理，已授权链路）。

每篇流程: create_media -> PUT 预签名URL上传 -> add_knowledge
断点续传: 已成功的文件记录在 logs/ima_uploaded.json，重跑会跳过。
用法: python tools/ima_bulk_upload.py [--limit N] [--dry-run]
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "pdf"
LOG_DIR = ROOT / "logs"
STATE = LOG_DIR / "ima_uploaded.json"
KB_ID = "ima_kb_uWQEj4wr"
DONE_TITLE = "2026-12-14 消费税改革.pdf"  # 已手工验证入库的那篇

KB_URL = None
HEADERS = None
SESSION = requests.Session()
REQ_ID = 100


def parse_sse(resp):
    resp.encoding = "utf-8"  # 关键: 否则中文被 latin-1 解成 mojibake
    for line in resp.text.splitlines():
        if line.startswith("data:"):
            outer = json.loads(line[5:].strip())
            if "error" in outer:
                raise RuntimeError(f"MCP error: {outer['error']}")
            result = outer.get("result", {})
            contents = result.get("content", [])
            if contents and contents[0].get("type") == "text":
                txt = contents[0]["text"]
                try:
                    return json.loads(txt)  # 内层 text 是 JSON 字符串
                except (json.JSONDecodeError, TypeError):
                    return txt
            return result
    raise RuntimeError("SSE 响应里没有 data 行: " + resp.text[:300])


def call_tool(name, arguments):
    global REQ_ID
    REQ_ID += 1
    body = {
        "jsonrpc": "2.0", "id": REQ_ID,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }
    for attempt in range(3):
        try:
            r = SESSION.post(KB_URL, headers=HEADERS, json=body, timeout=60)
            if r.status_code == 200:
                return parse_sse(r)
            err = f"HTTP {r.status_code}: {r.text[:200]}"
        except Exception as e:
            err = repr(e)
        if attempt < 2:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"tools/call {name} 失败: {err}")


def init_mcp():
    global KB_URL, HEADERS
    cfg = json.loads(os.environ["CODEBUDDY_MCP_CONFIG"])
    ima = cfg["mcpServers"]["ima-mcp"]
    KB_URL = ima["url"]
    HEADERS = dict(ima["headers"])
    HEADERS["Content-Type"] = "application/json"
    HEADERS["Accept"] = "application/json, text/event-stream"
    body = {
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {
            "protocolVersion": "2025-03-26", "capabilities": {},
            "clientInfo": {"name": "ima-bulk-upload", "version": "1.0"},
        },
    }
    r = SESSION.post(KB_URL, headers=HEADERS, json=body, timeout=30)
    if r.status_code != 200:
        raise RuntimeError(f"initialize 失败 HTTP {r.status_code}")
    sid = r.headers.get("mcp-session-id")
    if sid:
        HEADERS["Mcp-Session-Id"] = sid
    SESSION.post(KB_URL, headers=HEADERS,
                 json={"jsonrpc": "2.0", "method": "notifications/initialized"},
                 timeout=30)


def upload_one(pdf_path):
    name = pdf_path.name
    size = pdf_path.stat().st_size
    # 1) 创建 media
    media = call_tool("create_media", {
        "knowledge_base_id": KB_ID,
        "file_name": name,
        "file_ext": "pdf",
        "file_size": size,
        "content_type": "application/pdf",
        "apply_upload_mode": 1,
    })
    media_id = media["media_id"]
    up = media["upload_url"]
    # 2) PUT 上传
    data = pdf_path.read_bytes()
    assert len(data) == size
    resp = requests.put(up["presigned_url"], data=data,
                        headers=up["auth_headers"], timeout=120)
    if resp.status_code != 200:
        raise RuntimeError(f"COS PUT 失败 HTTP {resp.status_code}: {resp.text[:200]}")
    # 3) 入库
    call_tool("add_knowledge", {
        "knowledge_base_id": KB_ID,
        "media_id": media_id,
        "duplicate_name_strategy": "DUPLICATE_NAME_STRATEGY_SAVE",
    })
    return media_id


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    done = set()
    if STATE.exists():
        done = set(json.loads(STATE.read_text(encoding="utf-8")))
    done.add(DONE_TITLE)

    files = [p for p in sorted(PDF_DIR.glob("*.pdf")) if p.name not in done]
    if args.limit:
        files = files[: args.limit]
    print(f"待上传 {len(files)} 篇；已跳过 {len(done)} 篇", flush=True)
    if args.dry_run:
        for p in files:
            print(p.name)
        return

    init_mcp()
    ok, fail = 0, []
    for idx, p in enumerate(files, 1):
        try:
            mid = upload_one(p)
            done.add(p.name)
            STATE.write_text(json.dumps(sorted(done), ensure_ascii=False, indent=0),
                             encoding="utf-8")
            ok += 1
            print(f"[{idx:>3}/{len(files)}] OK   {p.name}  {mid[:40]}...", flush=True)
        except Exception as e:
            fail.append((p.name, repr(e)))
            print(f"[{idx:>3}/{len(files)}] FAIL {p.name}  {e}", flush=True)

    print(f"\n完成: 成功 {ok} / 失败 {len(fail)}", flush=True)
    for n, e in fail:
        print(f"  FAIL {n}: {e}")


if __name__ == "__main__":
    main()
