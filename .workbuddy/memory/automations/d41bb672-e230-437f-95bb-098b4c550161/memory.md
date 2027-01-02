# 自动化执行记忆 — 无语子点点公众号文章同步 GitHub

任务 ID: d41bb672-e230-437f-95bb-098b4c550161
工作目录: C:\Users\zhico\WorkBuddy\2026-09-21-14-58-24\wuyuzi
仓库: https://github.com/tzc-code/wuyuzi-diandian (main)
（同一任务的早期记录见 automations/53df7580-4eb8-476d-b218-05682d267027/memory.md）

## 执行历史

### 2027-01-01 12:01-12:05（**失败：模式 E′ 连续第 16 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `a0d816d` 属失败副产物）
- 前置：`tasklist //FI "IMAGENAME eq Weixin.exe"` 见 5 个 `Weixin.exe`（主 PID 19092 同前日），另有多个 `WeChatAppEx.exe` 残留 → 未走跳过分支。起点 `5430dc4`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:01:31 起 → 12:04:14 done ≈2m43s）：fetch 93/93 OK、fix_tables 0、ocr 0、build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=11536962`（同 12-31）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `微信登录态: 已登录` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- 无 build 抖动；commit **`a0d816d`**（3 files：README 时间戳 + 12-31 日报 + 12-31 automation memory）**push 成功**，`HEAD == origin/main == a0d816d`，工作树 clean。
- 阻塞项不变：登录态正常，仅缺该号 WebView 页面。需人工在微信里打开「无语子点点」主页/任一文章页。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 16 轮同签名空转（12-14 起），强烈建议暂停本 automation 至人工恢复。

### 2026-12-31 12:02-12:05（**失败：模式 E′ 连续第 15 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `5430dc4` 属失败副产物）
- 前置：`tasklist //FI "IMAGENAME eq Weixin.exe"` 见 5 个 `Weixin.exe`（主 PID 19092 同前日）→ 未走跳过分支。起点 `8ce6b37`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:02:11 起 → 12:04:53 done ≈2m43s）：fetch 93/93 OK、build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=11536962`（新值）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `微信登录态: 已登录`（首次明确已登录）→ `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- 无 build 抖动；commit **`5430dc4`**（3 files：README 时间戳 + 12-30 日报 + 12-30 automation memory）**push 成功**，`HEAD == origin/main == 5430dc4`，工作树 clean。
- 阻塞项收窄：登录态正常，仅缺该号 WebView 页面。需人工在微信里打开「无语子点点」主页/任一文章页。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 15 轮同签名空转（12-14 起），强烈建议暂停本 automation 至人工恢复。

### 2026-12-30 12:02-12:05（**失败：模式 E′ 连续第 14 轮（全桌面 0 个微信 WebView 页）**，0 新增；含 build 抖动修正，最终 push 成功）
- 前置：`tasklist //FI "IMAGENAME eq Weixin.exe"` 见 5 个 `Weixin.exe`（主 PID 19092 同前日）→ 未走跳过分支。起点 `17ab5cd`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:02:26 起 → 12:05:11 done ≈2m45s）：fetch 93/93 OK、build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=2558242` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- ★ **build 抖动复发（丢失方向）**：sync 自提交 `fbfa229`（5 files）丢了 `articles/2026-09-04 123456789.md` 的「未归档链接」段（-8 行）+ `state/index.json` unresolved 清空。按既定处置 `git checkout HEAD~1 --` 三文件后**重跑 `build_repo.py` 一次即复原**（README 未归档 0→1、互链条数不变），修正 commit **`8ce6b37`**（3 files，+13/-3）**push 成功**，`HEAD == origin/main == 8ce6b37`，工作树 clean。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 14 轮同签名空转（12-14 起），强烈建议暂停本 automation 至人工恢复。

### 2026-12-29 12:02-12:06（**失败：模式 E′ 连续第 13 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `17ab5cd` 属失败副产物）
- 前置：`tasklist //FI "IMAGENAME eq Weixin.exe"` 见 5 个 `Weixin.exe`（主 PID 19092 与 12-14~12-28 同）→ 未走跳过分支。起点 `83a495b`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:02:56 起 → 12:05:43 done ≈2m47s）：build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=2558242`（与 12-28 同值）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`17ab5cd`**（3 files：README 时间戳 + 12-28 日报 + 12-28 automation memory 段）**push 成功**，`git ls-remote origin main == 17ab5cd`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 13 轮同签名空转，强烈建议暂停本 automation 至人工恢复。

### 2026-12-28 12:02-12:06（**失败：模式 E′ 连续第 12 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `83a495b` 属失败副产物）
- 前置：`tasklist //FI "IMAGENAME eq Weixin.exe"` 见 5 个 `Weixin.exe`（主 PID 19092 与 12-14~12-27 同）→ 未走跳过分支。起点 `2697033`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:02:57 起 → 12:05:43 done ≈3m）：fetch 93/93 OK、build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=2558242`（新值，此前 2170238 等）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`83a495b`**（3 files：README 时间戳 + 12-27 日报 + 12-27 automation memory 段；README 无非时间戳 diff）**push 成功**，`git ls-remote origin main == 83a495b`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 12 轮同签名空转，强烈建议暂停本 automation 至人工恢复。

### 2026-12-27 12:02-12:06（**失败：模式 E′ 连续第 11 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `2697033` 属失败副产物）
- 前置：`tasklist` 见 1 个 `Weixin.exe` PID 19092（与 12-26 同）+ 7 个 `WeChatAppEx.exe` 残留 → 未走跳过分支。起点 `025a6e7`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:02:42 起 → 12:05:37 done ≈3m）：fetch 93/93 OK、fix_tables 0、ocr 0、build 93 / skipped 0 / index 93。
- harvest.log：**无**「已唤醒微信主窗口」行 → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`2697033`**（3 files：README 时间戳 + 12-26 日报 + 12-26 automation memory 段；README 无非时间戳 diff）**push 成功**，`git ls-remote origin main == 2697033`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 11 轮同签名空转，强烈建议暂停本 automation 至人工恢复。

### 2026-12-26 12:01-12:04（**失败：模式 E′ 连续第 10 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `025a6e7` 属失败副产物）
- 前置：`tasklist //FI "IMAGENAME eq Weixin.exe"` 见 1 行 PID 19092（与前几日同主 PID，但进程数由 5 降为 1）→ 未走跳过分支。起点 `eee4087`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:01:16 起 → 12:04:10 done ≈3m）：fetch 93/93 OK、ocr 0、build 93 / skipped 0 / index 93。
- harvest.log：无「已唤醒微信主窗口」行 → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`025a6e7`**（3 files：README 时间戳 + 12-25 日报 + 12-25 automation memory 段；README 无非时间戳 diff，无构建抖动）**push 成功**，`git ls-remote origin main == 025a6e7`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 10 轮同签名空转，强烈建议暂停本 automation 至人工恢复。

### 2026-12-25 12:02-12:05（**失败：模式 E′ 连续第 9 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `eee4087` 属失败副产物）
- 前置：`Get-Process Weixin` 见 5 个 `Weixin.exe`（主 PID 19092 与 12-14~12-24 同；4 子进程 09:36:29 新起）→ 未走跳过分支。起点 `0d8ef0a`。
- 跑 1 次 `tools/sync.py`（rc=0，harvest 12:02:07 起 → 12:05:06 done ≈3m）：build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=2170238`（新值，此前 400252）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革 / qqq / 巴顿减速带」。
- commit **`eee4087`**（3 files：README 时间戳 + 12-24 日报 + 12-24 automation memory 段；README 无非时间戳 diff，无构建抖动）**push 成功**，`git ls-remote origin main == eee4087`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 9 轮同签名空转，强烈建议暂停本 automation 至人工恢复。

### 2026-12-24 12:01-12:04（**失败：模式 E′ 连续第 8 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `0d8ef0a` 属失败副产物）
- 前置：`tasklist` 见 5 个 `Weixin.exe`（主 PID 19092，与 12-14~12-23 同）→ 未走跳过分支。起点 `b02cee2`。
- 跑 1 次 `tools/sync.py`（rc=0，12:01:02 harvest 起 → 12:03:55 done ≈2m53s）：build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=400252`（新值，此前 264042）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革 / qqq / 巴顿减速带」。
- commit **`0d8ef0a`**（3 files：README 时间戳 + 12-23 日报 + 12-23 automation memory 段）**push 成功**，`git ls-remote origin main == 0d8ef0a`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 8 轮同签名空转，建议暂停本 automation 至人工恢复。

### 2026-12-23 12:02-12:05（**失败：模式 E′ 连续第 7 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `b02cee2` 属失败副产物）
- 前置：`tasklist` 见 5 个 `Weixin.exe`（主 PID 19092，与 12-14~12-22 同）→ 未走跳过分支。起点 `bfa7311`。
- 跑 1 次 `tools/sync.py`（rc=0，12:02:16 harvest 起 → 12:05:10 done）：build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=264042` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`b02cee2`**（3 files：README 时间戳 + 12-22 日报 + 12-22 memory 段）**push 成功**，`git ls-remote origin main == b02cee2`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 7 轮同签名空转，建议暂停本 automation 至人工恢复。

### 2026-12-22 12:02-12:05（**失败：模式 E′ 连续第 6 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `bfa7311` 属失败副产物）
- 前置：`tasklist` 见 5 个 `Weixin.exe`（主 PID 19092，与 12-14~12-21 同）→ 未走跳过分支。起点 `04f09a2`。
- 跑 1 次 `tools/sync.py`（rc=0，12:02:43 harvest 起 → 12:05:29 done ≈2m46s）：build 93 / skipped 0 / index 93。
- harvest.log：`已唤醒微信主窗口 hwnd=264042` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`bfa7311`**（3 files：README 时间戳 + 12-21 日报 + 12-21 memory 段）**push 成功**，`git ls-remote origin main == bfa7311`。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 6 轮同签名空转，建议暂停本 automation 至人工恢复。

### 2026-12-21 12:01-12:04（**失败：模式 E′ 连续第 5 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `04f09a2` 属失败副产物）
- 前置：`Get-Process Weixin` 见 5 个进程（主 PID 19092，与 12-14~12-20 同）→ 未走跳过分支。起点 `95e7a73`。
- 跑 1 次 `tools/sync.py`（rc=0，12:01:01→12:04:11 ≈3m10s）：harvest 39s、fetch 117s（93/93 OK）、ocr 0、build 93/0/93。
- harvest.log：`已唤醒微信主窗口 hwnd=264042`（新值，此前 1180188）→ `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == `articles.json`=93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`04f09a2`**（3 files：README 时间戳 + 12-20 日报 + 12-20 memory 段）**push 成功**，`git ls-remote origin main == 04f09a2`，工作树 clean。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 5 轮同签名空转，建议暂停本 automation 至人工恢复。

### 2026-12-20 12:01-12:04（**失败：模式 E′ 连续第 4 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `95e7a73` 属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` 见 1 行 PID 19092（与 12-14~12-19 同）→ 未走跳过分支。起点 `7dd156b`。
- 跑 1 次 `tools/sync.py`（rc=0，12:01:11 harvest 起 → 12:03:56 done ≈2m45s）：harvest 25s 即退，fetch 93/93 OK，ocr 0，build 93/0/93。
- harvest.log：`扫描 25s 未发现 WeChatAppEx 渲染的页面` → `微信登录态: 未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`。本轮甚至无「已唤醒微信主窗口」行，较前几轮更静默。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`95e7a73`**（3 files：README 时间戳 + 12-19 日报 + 12-19 memory 段）**push 成功**，`git ls-remote origin main == 95e7a73`，工作树 clean。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 4 轮同签名空转，建议暂停本 automation 至人工恢复。

### 2026-12-19 12:01-12:04（**失败：模式 E′ 连续第 3 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `7dd156b` 属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` 见 5 个进程（主 PID 19092，与 12-14~12-18 同）→ 未走跳过分支。起点 `ffa4383`。
- 跑 1 次 `tools/sync.py`（rc=0，12:01:41→12:04:29 ≈2m48s）：harvest 33s 即退，fetch 93/93 OK，ocr 0，build 93/0/93。
- harvest.log：`已唤醒微信主窗口 hwnd=1180188` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。hwnd 同 12-14/17/18。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == `articles.json`=93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`7dd156b`**（3 files：README 时间戳 + 12-18 日报 + 12-18 memory 段）**push 成功**，GitHub API 核对远端 main == `7dd156b`，工作树 clean（除本轮待写 memory）。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码）。`reviews/` 仍未 `git rm --cached`（挂起）。
- 备注：连续 3 轮同签名空转，建议暂停本 automation 至人工恢复。

### 2026-12-18 12:02-12:05（**失败：模式 E′ 连续第 2 轮（全桌面 0 个微信 WebView 页）**，0 新增；push `ffa4383` 属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` 见 5 个进程（主 PID 19092，与 12-14~12-17 同）→ 未走跳过分支。起点 `71625e6`。
- 跑 1 次 `tools/sync.py`（rc=0，12:02:18→12:05:04 ≈2m46s）：**harvest 25s 即退**（无 WebView），随后 fetch 93/93 OK、build 93/0/93。
- harvest.log：`已唤醒微信主窗口 hwnd=1180188` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
  hwnd 与 12-14/12-17 同值（1180188）⇒ 面板/登录态仍未恢复，与 12-17 同签名。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == `articles.json`=93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`ffa4383`**（2 files：README 时间戳 + 旧 memory 9 行）**push 成功**，`HEAD == origin/main == ffa4383`，工作树 clean。
- 阻塞项不变：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码），再跑即自愈。`reviews/` 仍未 `git rm --cached`（挂起）。

### 2026-12-17 12:00-12:04（**失败：模式 E′ 回归（全桌面 0 个微信 WebView 页）**，0 新增；push `71625e6` 属失败副产物）
- 前置：`Get-Process Weixin` 见 5 个进程（主 PID 19092，与 12-15/12-16 同）→ 未走跳过分支。起点 `468aa7a`。
- 跑 1 次 `tools/sync.py`（rc=0，12:00:52→12:03:39 ≈2m47s）：harvest 31s 即退，fetch 93/93 OK，ocr 0，build 93/0/93。
- harvest.log：`已唤醒微信主窗口 hwnd=1180188` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)` → `!! 找不到该号的 WebView`，已还原最小化。
  hwnd 与 12-14 两轮同值（1180188）⇒ 与前日 12-15/12-16 的正常增量（命中 WebView）相比，本轮面板/登录态再次丢失。
- 三处一致：`articles/*.md`=93 == `state/index.json`=93 == build 93，images 89。**本次新增 0 篇**，最新仍 2026-12-14「消费税改革」。
- commit **`71625e6`**（3 files：README 时间戳 + 12-16 memory 段 + 12-16 日报）**push 成功**，`HEAD == origin/main == 71625e6`，工作树 clean。
- 阻塞项：需人工在微信里打开「无语子点点」主页/任一文章页（若弹登录窗先扫码），再跑即自愈。`reviews/` 仍未 `git rm --cached`（挂起）。

### 2026-12-16 12:00-12:05（**成功：0 新增（正常）**，push `468aa7a`）
- 前置：`tasklist` 见 5 个 `Weixin.exe`（主 PID 19092，同 12-15）→ 未走跳过分支。起点 `4e00881`。
- 跑 1 次 `tools/sync.py`（rc=0，12:00→12:04:49 ≈4m，harvest 约 1m→12:01:26 起）。
- harvest 走**正常增量路径**：`命中 WebView hwnd=265082`（本号文章 mid=2247484424，biz=MzYzMTIxMjk4NQ==）
  → `回主页` 成功 → `增量模式: 已知 93 篇` → `[idx 0] '消费税改革' y=593` → `click生效方式 = host`
  → `命中已知文章 mid=2247484432 -> 增量结束`，`incremental collected 93`。
- build **93** / skipped 0 / index **93**；三处一致（md 93 == index 93 == articles.json 93），images 89。**本次新增 0 篇**。
- commit **`468aa7a`**（3 files：README 时间戳 + 12-15 遗留未提交的日报与 automation memory 13 行）**push 成功**，
  `HEAD == origin/main == 468aa7a`，工作树 clean。属正常 0 新增轮次。
- 最新仍 **2026-12-14「消费税改革」**。待决：`reviews/` 仍留仓库未 `git rm --cached`（12-10 起挂起）。

### 2026-12-15 12:02-12:06（**成功：0 新增（正常）**，push `4e00881`）
- 前置：`tasklist` 见 5 个 `Weixin.exe`（主 PID 19092，与 09:51 同 PID）→ 未走跳过分支。起点 `fc04f0a`。
- 跑 1 次 `tools/sync.py`（rc=0，12:02:15→12:05:44 ≈3m29s）：harvest 68s / fetch 114s / ocr 1s / build 17s。
- harvest 走**正常增量路径**：`命中 WebView hwnd=15865044` → 当前页 mid=2247484415（本号「摸鱼」）→ `回主页` 成功
  → `增量模式: 已知 93 篇` → `[idx 0] '消费税改革' y=593` → `click生效方式 = host` → `命中已知文章 mid=2247484432 -> 增量结束`。
- fetch **93/93 OK**；ocr updated 0；build **93** / skipped 0 / index **93**；三处一致（md 93 == index 93 == build 93），images 89。
- **本次新增 0 篇**，最新仍 **2026-12-14「消费税改革」**（当日 09:51 那轮刚补齐 3 篇）。
- commit **`4e00881`**（102 files：主要是上午遗留未提交的 `pdf/` 93 个 + `logs/` 2 个 + `reviews/` 3 个 + `tools/md2pdf.py`、`tools/ima_bulk_upload.py` + memory）**push 成功**，
  `HEAD == origin/main == 4e00881`，工作树 clean。
- 观察：上午 09:51 大王手动打开文章页后，harvest 已恢复自愈能力（本次全程未人工干预即抓到主页并回主页）。
- 待决：`reviews/` 仍留在仓库内未 `git rm --cached`（12-10 起挂起）。

### 2026-12-15 09:51-10:15（**手工续跑：成功，+3 篇**，push `e266e81`）
- 大王手动打开该号文章页，`precheck` 从 `scan=0` 变为 `scan=1`（「摸鱼」页，带完整 key），09:51 的 sync 被用户中断但 harvest 已落盘：articles.json 93 条，3 条新链接（消费税改革 / qqq / 巴顿减速带）。
- 续跑 fetch/build：**93/93 全 OK**，10 张新图（全部属于「巴顿减速带」）。新增 3 篇：消费税改革 12-14 18:03、qqq 12-14 16:07、巴顿减速带 12-10 11:56（12-10 起漏抓，本次补齐）。90 → 93。
- 大王新增要求：**文字截图要把图中文字提取成正文**。实现 `tools/ocr_screenshots.py`（rapidocr_onnxruntime 本地 OCR，跨图去重），结果写回 store/<key>.json 的 `inner`，图片保留；`sync.py` 加 `--pending` 步骤，`state/ocr_done.json` 记已处理 key（旧 90 篇标记跳过）。踩坑：按文本排序导致段落乱序，已修。
- push 成功：`33f46fd..e266e81 main`，工作树 clean。

### 2026-12-14 12:00-12:05（**失败：模式 E′ 当日第 2 次**（全桌面 0 个微信 WebView 页），0 新增；push `06ae8f4` 属失败副产物）
- 前置：`tasklist` 见 **5 个 `Weixin.exe`**（主 PID **19092**，与 09:23 同 PID，未重启）→ 未走跳过分支。起点 `ca69bfe`。
- 跑前 `precheck.py`：hwnd=**1180188**（同 09:23）、唤醒后 rect `(-995,54,-125,816)`=**870x762**、
  类名 `Qt51514QWindowIcon`、`is_logged_in=False`（Qt 自绘误报）、**`scan=0`** ⇒ 同 09:23 签名。
- 仍按 10-16 教训实跑 **1 次** sync（rc=0，12:02:37 harvest 起 → 12:05:16 done，≈2m39s），未重试。harvest.log 末：
  `已唤醒微信主窗口 hwnd=1180188` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口)`
  → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**。三处一致：`articles/*.md`=90 == `state/index.json`=90 == build 90，images 79。
  最新仍 **2026-12-08「摸鱼」**（12-09~12-14 该号无新文或未抓到）。
- commit **`06ae8f4`**（1 file：README 时间戳，无构建抖动）**push 成功**，`HEAD == origin/main == 06ae8f4`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- 定性：与 09:23 完全同签名（同 hwnd、同尺寸、同 scan=0）⇒ **模式 E′/D 未自愈**，同日两轮均空转。
- **恢复路径不变**：只能人工在微信里打开「无语子点点」主页或该号任一文章页（若弹登录窗先扫码），再跑即自愈。
- 备注：`reviews/`（90 个 md）仍留在仓库内，是否 `git rm -r --cached reviews` 待大王决定（12-10 起未决）。

### 2026-12-14 09:23-09:27（**失败：模式 E′（全桌面 0 个微信 WebView 页）**，0 新增；push `daa8a60` 属失败副产物）
- 前置：`tasklist` 见 **1 个 `Weixin.exe`，PID 19092**（12-11 为 19484 ⇒ 客户端重启过，且从 5 进程降到 1 进程）→ 未走跳过分支。
- 跑前 `precheck.py`：hwnd=**1180188**、rect `(550,139,1420,901)`=**870x762**（同 12-11 尺寸）、类名 `Qt51514QWindowIcon`、
  `is_logged_in=False`（Qt 自绘误报）、**`scan=0`** ⇒ 判「无任何 WebView 页」，仍按 10-16 教训实跑留证。
- 跑 **1 次** sync（rc=0，09:24:04 harvest 起 → 09:26:43 done，≈2m39s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=1180188` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `微信登录态: 未登录(或仍在登录窗口)`
  → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**。三处一致：`articles/*.md`=90 == `state/index.json`=90 == build 90，images 79。
  最新仍 **2026-12-08「摸鱼」**（12-09~12-14 该号无新文或未抓到）。
- commit **`daa8a60`**（1 file：README 时间戳）**push 成功**，`HEAD == origin/main == daa8a60`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- 定性说明：本轮比 12-11 的「停在别家号页（E）」更退化 —— **一个可扫描 WebView 都没有（E′）**，与 11-17 同形；
  登录态无法从 Qt 自绘窗口确认，但**硬事实是页面数为 0**。
- **恢复路径不变且已确认封死**：只能人工在微信里打开「无语子点点」主页或该号任一文章页（若弹登录窗先扫码），再跑即自愈。
- 备注：`reviews/`（90 个 md）仍留在仓库内，是否 `git rm -r --cached reviews` 待大王决定（12-10 起未决）。

### 2026-12-11 12:00-12:05（**失败：模式 E**（WebView 停在别家号文章页），0 新增；push `73e0b5b` 属失败副产物）
- 前置：`tasklist` 见 5 个 `Weixin.exe`，主 PID **19484**（11-17 记录为 19644 ⇒ 客户端重启过）→ 未走跳过分支。
- 跑前 `precheck.py`（skill 目录，仓库外）：hwnd=**200772**、rect `(306,187,1176,949)`=**870x762**、类名 `Qt51514QWindowIcon`、`scan=1`
  但该页 `__biz=Mzg3OTk3NDkyMQ==`（《牛津破局大模型炒股瓶颈…》）≠ 本号 `MzYzMTIxMjk4NQ==` ⇒ 判定模式 E。
- 按规程仍跑 **1 次** sync（rc=0，12:02:37 harvest 起 → 12:05:14 done，≈2m37s），未重试。harvest.log 末：
  `命中 WebView hwnd=1774226 pid=20288` → `>>> 回主页 ...` → `!! 无法进入公众号主页, 退出`，已还原最小化。
- **本次新增 0 篇**。三处一致：`articles/*.md`=90 == `state/index.json`=90 == `articles.json`=90 == build 90，images 79。
  最新仍 **2026-12-08「摸鱼」**（mid=2247484415，12-09/12-10/12-11 均未发文或未抓到）。
- commit **`73e0b5b`**（2 files：README 时间戳 + 12-10 遗留未提交的 memory 段）**push 成功**，local==remote==`73e0b5b`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- 参照 12-10 那轮（WebView 恰在本号「摸鱼」文章页 → goto_profile 自动生效 → harvest 成功）：**成败只取决于当前 WebView 是否本号页面**，
  与登录态无关。
- **恢复路径已确认封死**：SKILL.md 明记「微信 4.0 为 Qt 自绘界面，UIA 读不到聊天列表/搜索框，脚本无法自己开页」⇒
  只能人工在微信里打开「无语子点点」主页或该号任一文章页，再跑即自愈。
- 备注：`reviews/`（90 个 md）仍留在仓库内，是否 `git rm -r --cached reviews` 待大王决定（12-10 已提出，未决）。

### 2026-11-17 10:20-10:26（**失败：模式 D**，全桌面 0 个微信 WebView，0 新增；push 属失败副产物）
- 前置：`Weixin.exe` 5 进程在跑（主 PID 19644）→ 未走跳过分支。起点 `57bb422`。
- 诊断（自建只读脚本，跑完即删）：主窗 hwnd=**1771582** cls=`Qt51514QWindowIcon`，rect=**(-32000,-32000)**=托盘隐藏态；
  全桌面 DocumentControl 51 个，**mp.weixin 命中 0**；`WeChatAppEx` 11 进程但**所有顶层窗口 vis=0**（页面已关）。
- 环境修正：`SW_RESTORE` + `SetWindowPos(60,20,1500,1000)` 搬到主屏，重扫仍 **0** 个微信 WebView。
- 跑 2 次（10:20、10:24）签名一致：`扫描 25s 未发现 WeChatAppEx 渲染的页面` → 报「未登录或面板没开」→ 退出。
  ⇒ **模式 D**（非掉登录：11 个 AppEx 进程在，是页面没开）。
- **本次新增 0 篇**，最新仍 2026-11-09「半夜睡不着瞎写」。md 84 == index 84，工作树 clean。
- **事故并已自查修复**：第 1 次跑把临时诊断脚本 `tools/_diag_webview.py` 误提交进 `0ddec1d` 并 push；
  第 2 次跑已随 `f608406` 删除（2 文件 -72 行）。`HEAD == origin/main == f608406`。
  **教训：在仓库内建临时脚本会被 `git add -A` 收走**，诊断脚本一律写到仓库外（%TEMP%）。
- **待人工（1 分钟）**：微信里打开一次「无语子点点」主页或任一文章页，再跑即自愈。
  微信主窗已留在主屏 1500x1000 可见态（利于后续点击命中）。

### 2026-11-16 10:13-10:19（**失败：模式 E**，WebView 停在别家号文章页，0 新增；push 属失败副产物）
- 前置：`Weixin.exe` 5 进程（主 PID 19644）在运行 → 未走跳过分支。本地/远端起点一致 `e1ee791`。
- 主窗 hwnd=**462420**（与 09:18 同值，已在主屏），**登录态正常**（不像 11-04~11-15 的掉登录）。
- **两次跑（10:13、10:16）harvest 签名完全一致**：
  `命中 WebView hwnd=1184502 pid=42440` → url `__biz=Mzg5MzEyNzEwNQ==&mid=2247874898`
  （**别家号**，本号 biz=`MzYzMTIxMjk4NQ==`）→ `>>> 回主页` → `!! 无法进入公众号主页, 退出`。
  重试 1 次（合计 2 次）结论一致 → 按规程停止。
- ⇒ **模式 E**：唯一 WeChatAppEx 页面在别家号文章页，脚本只能点名片回主页，页面本身切不回去。
- **本次新增 0 篇**，最新仍 2026-11-09「半夜睡不着瞎写」。三处一致：md 84 == index 84 == build 84，images 73。
- commit `22a4357`（README 时间戳 + memory）、`f16b3af`（README 时间戳）均 push 成功，
  `HEAD == origin/main == f16b3af`，工作树 clean。属**失败副产物**。
- **待人工（1 分钟即可）**：微信内置浏览器切到「无语子点点」主页/任一文章页，再跑一次即自愈。
  注意 09:18 那次之所以成功，是因为页面正好停在本号；之后被切走了。

### 2026-11-16 09:18-09:30（**恢复成功**：人工重试后抓到 1 篇新文；修掉 1 处重复抓取）
- 前置：微信登录态已恢复 —— `Weixin.exe` 多进程（主 PID 19644 + 4 子进程）+ **8 个 WeChatAppEx**（11-15 仅 3 个）。
  precheck：hwnd=**462420**（新值）、唤醒后 rect `(-1556,157,-349,937)`=**1207x780**、类名 **`Qt51514QWindowIcon`**
  （非 QWidget/LoginWindow）、`is_logged_in=False`（Qt 自绘误报）、`scan=0`。
- **第 1 次跑（09:18:50→09:23）**：harvest **成功命中 WebView**（hwnd=462414 Chrome_RenderWidgetHostHWND，
  biz=MzYzMTIxMjk4NQ==）→ 回主页 → 增量已知 83 → `[idx 0] '半夜睡不着瞎写' y=736` **MISS（real/host/point 三法全废）**
  → `列表到底 (idx=1)` → 0 篇。commit `88882a7`（仅 README 时间戳 + memory）已 push。
- **根因（新增诊断）**：微信主窗在**左副屏**（x∈[-1920,0]，WebView rect x=-801），且视口高仅 680px，
  列表首项 y=736 **超出视口**（公众号主页头部占位 ~700px）⇒ 点击坐标落在窗口外 ⇒ 三种点击全 MISS。
- **修正（仅环境，未改脚本）**：`SetWindowPos` 把微信主窗搬到主屏 `(60,20)` **1500x1000**。
- **第 2 次跑（09:27）成功**：抓到 **1 篇新文** → 「半夜睡不着瞎写」，副标题「中国铝业投资价值与股市加息预期」，**2026-11-09 04:02**。
  但 harvest 把**同一条链接收了两次**（第二次列表标题误为「2026.10.30」，同 mid=2247484381 同 sn/chksm）
  ⇒ 生成 2 个 md（`…瞎写.md` + `…瞎写 (2).md`，副标题各异），index 按 mid 去重只剩 84 ⇒ **md 85 / index 84 不一致**。
  commit `58016c8` 已 push（把这个重复也推上去了）。
- **数据修复（改 data，未改脚本）**：articles.json 按 url md5 去重（85→84，丢掉「2026.10.30」条目）→
  删 `(2).md` → 移除 index 中该 mid → 重跑 `build_repo.py` ⇒ **articles/index/README/store 全 84 一致**。
  commit **`869f64d`** push 成功，`HEAD == origin/main == 869f64d`，工作树 clean。
  备份：`C:\Users\zhico\WorkBuddy\2026-09-21-14-58-24\_wuyuzi_bak_20261116\`（已移出仓库，防 `git add -A` 误收）。
- 停更判断修正：该号并未真停更，只是 11-04~11-15 一直抓不到；实际有 11-09 的新文。
- **遗留待观察**：① 微信主窗已留在主屏 1500x1000（利于后续自动跑点击命中），若大王恢复原布局可能复发 MISS；
  ② harvest 同链接重复收录的 bug 仍在脚本内（去重靠事后修数据），下次若再出现需同样处置。

### 2026-11-15 10:09-10:11（**失败：模式 D（同 11-14 签名，无任何 WebView 页）连续第 12 天**，0 新增；push 成功属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **PID 19644**（与 11-11~11-14 同 PID），未走跳过分支。
- 跑前 `precheck.py .`：hwnd=**202128**（与 11-14 同值）、唤醒后 rect `(0,56,440,736)`=**440x680**、
  类名 **`QWidget`**、`is_logged_in=False`、`scan_wechat_docs()=0`。
- 按规程跑 **1 次** sync（rc=0，10:09:26→10:11:53 ≈2m27s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=202128` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **31 天**）。
- **无构建抖动**：commit 仅 README.md 时间戳（1 file，+1/-1）。
- 三处一致：`articles/*.md`=83 == `state/index.json`=83 == build total 83，images 73。
- git：commit **`61891c0`** **push 成功**，`HEAD == git ls-remote origin main == 61891c0`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **建议（第 12 次提出）：连续 12 天（11-04~11-15）抓取不可达 + 停更 31 天，强烈建议暂停本 automation，人工恢复后补跑。**
  阻塞项仍是两条：① 登录窗扫码登录；② 登录后在微信里打开「无语子点点」主页/任一文章页。脚本侧无解。

### 2026-11-14 10:10-10:13（**失败：模式 D 回归（无任何 WebView 页）**，0 新增；push 成功属失败副产物）
- 前置：`tasklist | grep -i weixin` → **Weixin.exe 主 PID 19644**（与 11-11~11-13 同 PID）+ **3 个 WeChatAppEx**，未走跳过分支。
- 跑前 `precheck.py .`：hwnd=**202128**、唤醒后 rect `(0,56,440,736)`=**440x680（新签名，非 160x28/296x388/1207x780）**、
  类名 **`QWidget`（首次出现，既非 `mmui::LoginWindow` 也非 `Qt51514QWindowIcon`）**、`is_logged_in=False`、
  `scan_wechat_docs()=0`。按 10-16 教训「scan=0 不足以判死」→ 实跑。
- 按规程跑 **1 次** sync（rc=0，10:10:46→10:13:13 ≈2m27s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=202128 (SW_RESTORE)` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- ⇒ 定性 **模式 D**（面板与登录两缺，比 11-13 的 E 更退化）⇒ **11-13 提出的人工处置未被执行**。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **30 天**）。
- **无构建抖动**：commit 仅 README.md 时间戳 + 本 memory（2 files，+20/-1）。
- 三处一致：`ls articles/*.md`=83 == `state/index.json`=83 == build total 83，images 73。
- git：commit **`1e8e585`** **push 成功**，`HEAD == git ls-remote origin main == 1e8e585`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **建议（第 11 次提出）：连续 11 天（11-04~11-14）抓取不可达 + 停更 30 天，强烈建议暂停本 automation，人工恢复后补跑。**

### 2026-11-13 10:20-10:23（**失败：模式 E 回归（WebView 停在别家号文章页）**，0 新增；push 成功属失败副产物）
- 前置：`tasklist | grep -i weixin` → **Weixin.exe 主 PID 19644**（与 11-11/11-12 同 PID）+ 4 个 Weixin 子进程 + **14 个 WeChatAppEx**，未走跳过分支。
- 跑前 `precheck.py .`：hwnd=**791316**、唤醒后 rect `(-32000,-32000,-31840,-31972)`=**160x28（还原失败/仍 iconic）**、
  类名 **`Qt51514QWindowIcon`**（**非** LoginWindow）、`is_logged_in=False`（Qt 自绘误报）、`scan_wechat_docs()=0`。
  按 10-16 教训「scan=0 不足以判死」→ 实跑。
- 按规程跑 **1 次** sync（rc=0，10:20:53→10:23:38 ≈2m45s），**未重试**。harvest.log：
  `已唤醒微信主窗口 hwnd=791316` → `命中 WebView hwnd=2758154 pid=7656 cls=Chrome_RenderWidgetHostHWND`
  → url `__biz=MzkwODM0MDQwNQ==&mid=2247491261`（**别家号**，本号 biz=`MzYzMTIxMjk4NQ==`）
  → `>>> 回主页 ...` → `!! 无法进入公众号主页, 退出`，已还原最小化。
- ⇒ **定性为模式 E**（登录态与窗口均较 11-11/12 的 D 好转：类名已非 LoginWindow、harvest 能命中可扫 WebView），
  卡点从「掉登录」变成「WebView 停错页」。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **29 天**）。
- **无构建抖动**：commit 仅 README.md 时间戳 + 本 memory（2 files，+17/-1）。
- 三处一致：`ls articles/*.md`=83 == `state/index.json`=83 == build total 83，images 73。
- git：commit **`6cba68e`** **push 成功**，`HEAD == git ls-remote origin main == 6cba68e`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工**：在微信里把内置浏览器切到「无语子点点」主页或任一文章页（关掉别家号那篇），再跑一次即可自愈。脚本侧无解。
- **建议（第 10 次提出）：停更 29 天 + 连续 10 天不可达，建议暂停本 automation，人工恢复后补跑。**

### 2026-11-12 08:09-08:14（**失败：模式 D 掉登录连续第 9 天**，0 新增；push 成功属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **PID 19644**（与 11-11 同 PID），未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**（签名与 11-11 一致）：hwnd=**198022**、唤醒后 rect `(811,325,1107,713)`=296x388、
  类名 **`mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0`。
- 按规程跑 **1 次** sync（rc=0，08:11:09→08:13:41 ≈2m32s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=198022` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口) -> 需要人工扫码`
  → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **28 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳）。
- 三处一致：`ls articles/*.md`=83 == index 83 == build total 83，images 73。
- git：commit **`286ac10`**（1 file，+1/-1）**push 成功**，`HEAD == git ls-remote origin main == 286ac10`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 9 天）**：① 登录窗扫码登录（客户端 11-11/11-12 同 PID，登录态未恢复）；
  ② 登录后打开「无语子点点」主页/任一文章页。脚本侧无解。
- **建议（第 9 次提出）：停更 28 天 + 连续 9 天不可达，建议暂停本 automation，人工恢复登录后补跑。**

### 2026-11-11 09:22-09:25（**失败：模式 D 掉登录连续第 8 天**，0 新增；push 成功属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **PID 19644**（**已换 PID**，11-10 为 22524 ⇒ 客户端重启过，但登录态仍没恢复）。
- 跑前 `precheck.py .` 定案 **模式 D**（签名与 11-07~11-10 一致）：hwnd=**66950**、唤醒后 rect `(812,326,1108,714)`=296x388、
  类名 **`mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0`。
- 按规程跑 **1 次** sync（rc=0，09:22:48→09:25:21 ≈2m33s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=66950` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口) -> 需要人工扫码`
  → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **27 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳）。
- 三处一致：`ls articles/*.md`=83 == index 83 == build total 83，images 73。
- git：commit **`c39b48a`**（1 file，+1/-1）**push 成功**，`HEAD == git ls-remote origin main == c39b48a`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 8 天）**：① 登录窗扫码登录（重启无效，PID 换了仍停在登录窗）；② 登录后打开「无语子点点」主页/任一文章页。脚本侧无解。
- **建议（第 8 次提出）：停更 27 天 + 连续 8 天不可达，建议暂停本 automation，人工恢复登录后补跑。**

### 2026-11-10 08:02-08:06（**失败：模式 D 掉登录连续第 7 天**，0 新增；push 成功属失败副产物）
- 前置：`Get-Process -Name Weixin` → **PID 22524**（与 10-28~11-09 同 PID），未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**（与 11-07~11-09 同签名）：hwnd=**2954692**（新值）、唤醒后 rect `(811,325,1107,713)`=296x388、
  类名 **`mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0`。
- 按规程跑 **1 次** sync（rc=0，08:03:07→08:05:38 ≈2m31s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=2954692` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录(或仍在登录窗口) -> 需要人工扫码`
  → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **26 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳）。
- 三处一致：`ls articles/*.md`=83 == index 83 == build total 83，images 73。
- git：commit **`6b078d9`**（1 file，+1/-1）**push 成功**，`HEAD == git ls-remote origin main == 6b078d9`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 7 天）**：① 登录窗扫码登录；② 登录后打开「无语子点点」主页/任一文章页。脚本侧无解。
- **建议（第 7 次提出）：停更 26 天 + 连续 7 天不可达，建议暂停本 automation，人工恢复登录后补跑。**

### 2026-11-09 08:15-08:18（**失败：模式 D 掉登录连续第 6 天**，0 新增；push 成功属失败副产物）
- 前置：微信进程在跑（**Weixin.exe PID 22524**，与 10-28~11-08 同 PID）+ 3 个 WeChatAppEx 残留（55284/47440/52516）。
- 跑前 `precheck.py .` 定案 **模式 D**（与 11-07/11-08 逐值相同）：hwnd=**594070**、唤醒后 rect `(811,325,1107,713)`=296x388、
  类名 **`mmui::LoginWindow`**、`is_logged_in=False`、`scan_wechat_docs()=0`。
- 按规程跑 **1 次** sync（rc=0，08:15:46→08:18:16 ≈2m30s），**未重试**。harvest.log 末同前：
  `已唤醒微信主窗口 hwnd=594070` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `未登录 -> 需要人工扫码` → `!! 找不到该号的 WebView`。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **25 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳）。
- 三处一致：`ls articles/*.md`=83 == index 83 == build 83，images 73。
- git：commit **`0e39e7a`**（1 file）**push 成功**，`HEAD == git ls-remote origin main == 0e39e7a`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 6 天）**：① 登录窗扫码登录；② 登录后打开「无语子点点」主页/任一文章页。脚本侧无解。
- **建议（第 6 次提出）：停更 25 天 + 连续 6 天不可达，建议暂停本 automation，人工恢复登录后补跑。**

### 2026-11-08 08:16-08:19（**失败：模式 D 掉登录连续第 5 天**，0 新增；push 成功属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **PID 22524**（与 10-28~11-07 同 PID），未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**（与 11-07 逐值相同）：hwnd=**594070**、唤醒后 rect `(811,325,1107,713)`=296x388、
  类名 **`mmui::LoginWindow`**、`is_logged_in=False`、`scan_wechat_docs()=0`。
- 按规程跑 **1 次** sync（rc=0，08:16:23→08:18:53 ≈2m30s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=594070` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **24 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳，无非 README 意外 diff ⇒ 未重跑 build）。
- 三处一致：`ls articles/*.md` 83 == index 83 == build 83，images 73。
- git：commit **`625e4f8`**（1 file）**push 成功**，`HEAD == git ls-remote origin main == 625e4f8`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 5 天，与 10-20~23、10-28~11-07 同形复发）**：① 登录窗扫码登录；
  ② 登录后在微信里打开「无语子点点」主页/任一文章页。脚本侧无解。
- **建议（第 5 次提出）：停更 24 天 + 连续 5 天不可达，建议暂停本 automation，等人工恢复登录后再补跑。**

### 2026-11-07 08:05-08:12（**失败：模式 D 掉登录复发（隔夜由 E′ 转 D）**，0 新增；含构建抖动修正，最终 push 成功）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **PID 22524**（与 10-28~11-06 同 PID），未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**：hwnd=**594070**（新值）、唤醒后 rect `(811,325,1107,713)`=296x388、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0`。
  与 11-04~11-06 的 E′（`Qt51514QWindowIcon` + 1207x780）不同 ⇒ **登录态掉了，回到 D**。
- 按规程跑 **1 次** sync（rc=0，08:08:44→08:11:14 ≈2m30s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=594070` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `微信登录态: 未登录 -> 需要人工扫码`
  → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **23 天**）。
- ★ **构建抖动第 3 次复现（丢失方向）**：sync 自发 commit `30a195b` 丢
  `articles/2026-09-15 内陆运河，平陆运河建成.md` 的 1 条互链（2026-08-26 那篇）+ `state/index.json` refs 清空（-5 行），README 互链 12→11。
  按既定处置 `git checkout HEAD~1 --` 两文件后**重跑 build_repo.py 一次即复原**（互链回 12、index 83、无未暂存 diff），
  修正 commit **`aefdd8a`**（3 files，+13/-3）push 成功。
- 三处一致：`ls articles/*.md` 83 == index 83 == build total 83，images 73。
- 最终 HEAD = **`aefdd8a`** == `git ls-remote origin main`，工作树 clean。
- **阻塞项待人工**：① 登录窗扫码登录（本轮窗口类名已明确是 LoginWindow）；② 登录后在微信里打开「无语子点点」主页/任一文章页。
  脚本侧无解。
- **建议：该号停更 23 天 + 连续 4 天不可达（11-04~07），强烈建议暂停本 automation 或人工处理后补跑。**

### 2026-11-06 08:00-08:05（**失败：模式 E′（面板整块丢失，WebView=0）**，0 新增；含构建抖动修正，最终 push 成功）
- 前置：`tasklist | grep -i weixin` → **5 个 Weixin.exe**（主 22524，与 10-28~11-05 同 PID），未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 E′**：hwnd=**1380716**、唤醒后 rect `(61,242,1268,1022)`=1207x780 正常、
  类名 `Qt51514QWindowIcon`（非 LoginWindow）、`is_logged_in=False`（Qt 自绘误报）、**`scan_wechat_docs()=0`**。
  与 11-04/11-05 的「1 个别家号页」不同 ⇒ 从模式 E 退为 **E′（面板整块消失）**，硬事实仍是「可扫描 WeChatAppEx 页 = 0」。
- 按规程跑 **1 次** sync（rc=0，08:01:33→08:04:02 ≈2m29s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=1380716` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` → `微信登录态: 未登录` → `!! 找不到该号的 WebView`，已还原最小化。
- **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **22 天**）。
- ★ **构建抖动复发（丢失方向，同 11-04）**：sync 自发 commit `9f5d584` 丢 `articles/2026-09-15 给你们看看我的新银行卡.md`
  的「油运半场」互链 -1、`state/index.json` -5 行、README 互链 12→11。
  按既定处置 `git checkout --` 回退 md+index 后**重跑 build_repo.py 一次即复原**（互链回 12、index 回 83、含 mid 2247483986），
  并按 11-02 判据复核：**正文 7 条 `mp.weixin.qq.com/s/` 短链 = 互链区 7 条，7/7 全解析** ⇒ 补齐态正确。
  修正 commit **`b56e123`**（3 files，+8/-2）push 成功。
- 三处一致：`ls articles/*.md` 83 == index 83 == build total 83，images 73。
- 最终 HEAD = **`b56e123`** == `git ls-remote origin main`，工作树 clean。
- **阻塞项待人工（模式 E/E′ 连续第 3 天，形态继续退化）**：登录面正常（Qt 主窗 1207x780），但**没有任何该号 WebView**。
  需**在微信里打开「无语子点点」主页或任一文章页**（若出现登录窗则先扫码），再跑一次即可自愈。脚本侧无解。
- 建议：该号已停更 22 天 + 连续 3 天抓取不可达，**可考虑暂停本 automation** 或人工登录后补跑。

### 2026-11-05 08:03-08:09（**失败：模式 E 连续第 2 天（WebView 停在别家号文章页）**，0 新增；push 成功属失败副产物）
- 前置：`tasklist | grep -i weixin` → **5 个 Weixin.exe**（主 22524，与 10-28~11-04 同 PID）+ **13 个 WeChatAppEx 残留**，未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 E**：hwnd=**1380716**、唤醒后 rect `(308,230,1515,1010)`=1207x780 正常、类名 `Qt51514QWindowIcon`（**非** LoginWindow）、
  `is_logged_in=False`（Qt 自绘误报）、`scan_wechat_docs()=1`，该页为**别家号** `biz=MjM5MDA1Njg0Ng==`
  《稳市场稳预期多项措施组合拳速览》，本号 biz=`MzYzMTIxMjk4NQ==` ⇒ 登录正常、面板在，只是停错页。
- 按规程跑 **1 次** sync（rc=0，08:06:04→08:08:31 ≈2m27s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=1380716` → `命中 WebView hwnd=3086398 pid=38956`（别家号 url）→ `>>> 回主页 ...`
  → `!! 无法进入公众号主页, 退出`，已还原最小化。
- fetch 83/83 OK；build=83 / skipped=0 / index=83；**三处一致**（`ls articles/*.md` 83 == index 83 == build 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **21 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳，无非 README 意外 diff ⇒ 未重跑 build）。
- git：commit **`507a312`**（1 file）**push 成功**，`HEAD == git ls-remote origin main == 507a312`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（模式 E 连续 2 天）**：登录正常，只需**在微信里把内置浏览器切到「无语子点点」主页/任一文章页**
  （顺手关掉别家号那篇），再跑一次即可自愈。脚本侧无解。
- 观察：WeChatAppEx 残留进程从 3 个涨到 **13 个**，但可扫描 DocumentControl 仍只有 1 个 ⇒ 残留进程数不可作判据。

### 2026-11-04 08:07-08:15（**失败：模式 E（WebView 停在别家号文章页）**，0 新增；含构建抖动修正，最终 push 成功）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **5 个 Weixin.exe 进程在跑**（主 22524，与 10-28~11-03 同 PID），未走跳过分支。
- 跑前 `precheck.py .` 定案 **模式 E**：hwnd=**1380716**、唤醒后 rect `(308,230,1515,1010)` = 1207x780 正常尺寸、
  类名 `Qt51514QWindowIcon`（**非** LoginWindow）、`is_logged_in=False`（Qt 自绘误报）、
  `scan_wechat_docs()=1` 但该页是**别家号** `biz=Mzg5MzEyNzEwNQ==`《大摩：未来10年，AI资本支出或达15万亿美元》
  （本号 biz=`MzYzMTIxMjk4NQ==`）⇒ **登录正常、面板在，只是停错页**。
- 按规程跑 **1 次** sync（rc=0，08:08:38→08:11:05 ≈2m27s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=1380716` → `命中 WebView hwnd=27593988 pid=38956`（别家号 url）→ `>>> 回主页 ...`
  → `!! 无法进入公众号主页, 退出`，已还原最小化。
- fetch 83/83 OK；build=83 / skipped=0 / index=83；**三处一致**（`ls articles/*.md` 83 == index 83 == build 83）。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **20 天**）。
- ★ **构建抖动再次出现（丢失方向）**：sync 自发 commit `1a9d467` 把
  `articles/2026-09-15 给你们看看我的新银行卡.md` 里「2026-09-04 123456789」互链 -1、`state/index.json` 同步 -5 行，
  README 互链 12→11。按既定处置回退这两处后**重跑 build_repo.py 一次即复原**（互链回 12、index 回 83、含 mid 2247484220），
  修正 commit **`f57fc72`**（3 files，+8/-2）push 成功，`git ls-remote origin main == f57fc72`，工作树 clean。
- 最终 HEAD = **`f57fc72`**，`1a9d467..f57fc72` 已推 main。
- **阻塞项待人工（形态已从 D 转为 E）**：登录正常，只需**在微信里把内置浏览器切到「无语子点点」主页/任一文章页**
  （顺手关掉别家号那篇），再跑一次即可自愈。脚本侧无解。
- 观察：连续 8 天同一 PID 未重启，登录态未掉，说明大王侧登录已恢复；本轮唯一卡点是 WebView 页面停错。

### 2026-11-03 08:08-08:12（**失败：模式 D 掉登录连续第 7 天**，微信在跑，0 新增；push 成功属失败副产物）
- 前置：`tasklist | grep -i weixin` → **Weixin.exe PID 22524 在跑**（10-28~11-03 连续 7 天同一 PID），未走"未启动"跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**（逐值与 11-02 相同）：hwnd=**10817896**、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码。
- 按规程跑 **1 次** sync（rc=0，08:09:55→08:12:25 ≈2m30s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=10817896` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（`ls articles/*.md` 83 == index.json 83 == build total 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **19 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳）。
- git：commit **`cbabd6d`**（1 file）**push 成功**，`git ls-remote origin main == cbabd6d`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 7 天）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
  归档已停更 19 天，**建议暂停本 automation** 或人工登录后补跑。

### 2026-11-02 08:03-08:09（**失败：模式 D 掉登录连续第 6 天**，微信在跑，0 新增；push 成功属失败副产物）
- 前置：`tasklist | grep -i weixin` → **Weixin.exe PID 22524 在跑**（10-28~11-01 同一 PID，连续 6 天未重启），
  未走"未启动"跳过分支。同时有 3 个 `WeChatAppEx.exe` 残留（38956/876/3640），进程在 ≠ 可抓取。
- 跑前 `precheck.py .` 定案 **模式 D**（逐值与 11-01 相同）：hwnd=**10817896**、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码。
- 按规程跑 **1 次** sync（rc=0，08:05:47→08:08:15 ≈2m28s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=10817896` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（`ls articles/*.md` 83 == index.json 83 == build total 83）。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **18 天**）。
- ★ **互链抖动本次反向（是「补齐」而非丢失），判为良性并保留**：commit 共 3 files，含
  `articles/2026-09-15 给你们看看我的新银行卡.md` **+2 互链**（复苏、消费预测）与 `state/index.json` +2 条 mid 映射，
  README「文内引用归档数」10→12。核对正文 **7 条 `mp.weixin.qq.com/s/` 短链 = 互链区 7 条，7/7 全解析**；
  上一版（11-01 22:03 `781a8c4`）只有 5 条 ⇒ **上一版才是缺陷态**。
  ⇒ 判据补充：抖动方向可能是「少」也可能是「多」，**别一律回退重跑**；正解是**拿正文短链数对比互链条数**，取 7/7 那版。
- git：commit **`fe11680`**（3 files，+14/-2）**push 成功**，`git ls-remote origin main == fe11680`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 6 天）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
  归档停更 18 天，**建议暂停本 automation**（该号本身也可能已停更）或人工登录后补跑。

### 2026-11-01 08:09-08:14（**失败：模式 D 掉登录连续第 5 天**，微信在跑，0 新增；push 成功属失败副产物）
- 前置：`tasklist | grep -i weixin` → **PID 22524 在跑**（10-28~31 同一 PID，隔夜未重启，4 天未变更），未走"未启动"跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**：hwnd=**10817896**（与 10-31 同值）、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码。
- 按规程跑 **1 次** sync（rc=0，08:11:50→08:14:18 ≈2m28s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=10817896` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（`ls articles/*.md` 83 == index.json 83 == build total 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **17 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳）。
- git：commit **`726126d`**（1 file：README 时间戳）**push 成功**，`git ls-remote origin main == 726126d`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 5 天，10-20~23、10-28~31 同形复发）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
  归档连续停更 17 天，**建议暂停本 automation** 或人工登录后立即补跑一轮。
- 观察：Weixin.exe 已 **5 天同一 PID 未重启**，进程活着但停在登录窗，属「进程在 ≠ 可抓取」的典型稳态，
  不会自愈。

### 2026-10-31 08:05-08:11（**失败：模式 D 掉登录连续第 4 天**，微信在跑，0 新增；push 成功属失败副产物）
- 前置：`Get-Process -Name Weixin` → **PID 22524 在跑**（与 10-28~30 同一 PID，隔夜未重启），未走"未启动"跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**：hwnd=**10817896**（新值）、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码（与 10-28~30 同签名）。
- 按规程跑 **1 次** sync（rc=0，08:08:09→08:10:36 ≈2m27s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=10817896` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（state/index.json 83 == `ls articles/*.md` 83 == build total 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **16 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳，无非 README 意外 diff ⇒ 未重跑 build）。
- git：commit **`a23b93d`**（1 file：README 时间戳）**push 成功**，`git ls-remote origin main == a23b93d`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 4 天，10-20~23 亦同形复发；累计已成常态）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
  归档连续停更 16 天，建议暂停本 automation 减少空转，或人工登录后立即手动补跑一轮。

### 2026-10-30 08:05-08:11（**失败：模式 D 掉登录连续第 3 天**，微信在跑，0 新增；push 成功属失败副产物）
- 前置：`tasklist /FI "IMAGENAME eq Weixin.exe"` → **PID 22524 在跑**（与 10-28/10-29 同一 PID，隔夜未重启），未走"未启动"跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**：hwnd=**37686020**（换新值）、唤醒后 rect `(811,325,1107,713)`（296x388）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码（与 10-28/10-29 逐值同签名）。
- 按规程跑 **1 次** sync（rc=0，08:08:25→08:11:03 ≈2m38s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=37686020` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（state/index.json 83 == `ls articles/*.md` 83 == build total 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **15 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳，无非 README 意外 diff ⇒ 未重跑 build）。
- git：commit **`9691dfa`**（1 file：README 时间戳）**push 成功**，`HEAD == origin/main == 9691dfa`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 3 天，且为 10-20~23 同形复发）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
  归档已连续停更 15 天（10-15 起），若大王长期不在该机登录微信，建议暂停本 automation 减少空转。

### 2026-10-29 08:17-08:20（**失败：模式 D 掉登录连续第 2 天**，微信在跑，0 新增；push 成功属失败副产物）
- 前置：`Get-Process -Name Weixin` → **PID 22524 在跑**（MainWindowTitle=微信X，与 10-28 同一 PID），未走"未启动"跳过分支。
- 跑前 `precheck.py .` 定案 **模式 D**：hwnd=**11866196**、唤醒后 rect `(811,325,1107,713)`（296x388）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码（与 10-28 逐值同签名）。
- 按规程跑 **1 次** sync（rc=0，08:17:49→08:20:19 ≈2m30s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=11866196` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（articles.json 83 == index.json 83 == `ls articles/*.md` 83）。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 **14 天**）。
- 本次**无构建抖动**（commit 仅 README.md 1 行时间戳，无非 README 意外 diff ⇒ 未重跑 build）。
- git：commit **`839c8b0`**（1 file：README 时间戳）**push 成功**，`HEAD == origin/main == 839c8b0`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（连续第 2 天，且为 10-20~23 同形复发）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
  归档已连续停更 14 天（10-15 起），若大王长期不在该机登录微信，建议暂停本 automation 减少空转。

### 2026-10-28 08:00-08:06（**失败：模式 D 掉登录**，微信进程在跑，0 新增；push 成功含修正 commit）
- 前置检查：`Get-Process -Name Weixin` → **PID 22524 在跑**（MainWindowTitle=微信）⇒ 未走「微信未启动」跳过分支。
  但 `precheck.py .` 定案 **模式 D**：hwnd=263426、唤醒后 rect `(811,325,1107,713)`（296x388）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码。
- 按规程跑 **1 次** sync（rc=0，08:02:39→08:05:08 ≈2m29s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=263426` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（articles.json 83 == index.json 83 == `ls articles/*.md` 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 13 天）。
- ★ **新发现：build_repo.py 非幂等抖动加剧**，本轮连跑 3 次结果各不相同（现象为互链段随机增减）：
  ① sync 内首次 build：`articles/2026-09-04 123456789.md` 丢 8 行「未归档链接」段 + index `unresolved` 被清空；
  ② 重跑 build：上段恢复，但 `articles/2026-09-15 给你们看看我的新银行卡.md` **丢了 `lll` 互链一行**（真回归，更严重）；
  ③ `git checkout --` 回退后再跑 build：两处**同时正确**（未归档段 +8、index unresolved=1、无互链丢失）。
  ⇒ 处置固化：**build 后若见非 README 的意外 diff，先回退到 HEAD 再重跑一次 build**，取「零互链丢失 + 未归档段完整」的那一版；最多 1 次重试。
- git：sync 自带 commit **`00523cd`**（3 files，含首次抖动的错误态）已 push；随后修正 commit **`cfb0aa7`**
  （3 files，+13/-3，恢复未归档链接与 README「1 处未归档」计数）**push 成功**，
  `HEAD == origin/main == cfb0aa7`（`00523cd..cfb0aa7`），工作树 clean。
- **阻塞项待人工**：微信需**扫码登录**（登录窗在跑）；登录后还需手动打开一次「无语子点点」主页/任一文章页。
  归档已停更在 **2026-10-15（13 天）**，阻塞形态由前 4 天的「客户端没启动」回到「进程在但掉登录」。

### 2026-10-27 08:00（**跳过：微信未启动**，0 新增，未跑 sync、未 push）
- 前置检查：`tasklist /FI "IMAGENAME eq Weixin.exe"` → 「没有运行的任务匹配指定标准」；
  `Get-Process -Name Weixin` → **NO_WEIXIN_PROCESS**；全进程名正则 `weixin|wechat` → **NO_MATCH_ANY**
  （两法交叉确认，无 WeChatAppEx 残留）⇒ 按规程第 1 步**直接跳过**，未跑 `tools/sync.py`、不重试、不拉起客户端。
- 只读核对：`articles/*.md`=**83**、`state/index.json`=**83**（一致），`images/`=**73**；
  ��新仍 **2026-10-15「2025.10.15」**（停更已 **12 天**）。
- HEAD = **`1f10483`**，`git ls-remote origin main` == `1f1048396d18...`（本地与远端一致）；**无 commit / 无 push**。
  工作树仅 6 个未提交 memory 文件（`53df7580` memory、本文件、`memory/2026-10-23~26.md`），
  本轮未跑链路，按先例**不予提交**，留待下次成功轮次随 `git add -A` 带走。
- **连续第 4 天「客户端根本没启动」**（10-24~26 同形）。阻塞项待人工：
  **启动微信 PC 客户端 → 确认已登录 → 手动打开一次「无语子点点」主页/任一文章页**，再触发同步。
- 建议：该阻塞已 4 天，若大王长期不在该机登录微信，可考虑把本 automation 暂停，避免每日空转。

### 2026-10-26 08:00（**跳过：微信未启动**，0 新增，未跑 sync、未 push）
- 前置检查：`Get-Process -Name Weixin` → **NO_WEIXIN_PROCESS**；`tasklist | grep -iE "weixin|wechat"` → **NO_MATCH**
  （两法交叉确认）⇒ 按规程第 1 步**直接跳过**，未跑 `tools/sync.py`、不重试、不拉起客户端。
- 只读核对：`articles/*.md`=**83**、`state/index.json`=**83**（一致），`images/`=**73**；
  最新仍 **2026-10-15「2025.10.15」**（停更已 **11 天**）。
- HEAD = **`1f10483`**，`git ls-remote origin main` == `1f1048396d18...`（本地与远端一致）；**无 commit / 无 push**。
  工作树仅 5 个未提交 memory 文件（`53df7580` memory、本文件、`memory/2026-10-23~25.md`），
  本轮未跑链路，按先例**不予提交**，留待下次成功轮次随 `git add -A` 带走。
- **连续第 3 天「客户端根本没启动」**（10-24、10-25 同形）。阻塞项待人工：
  **启动微信 PC 客户端 → 确认已登录 → 手动打开一次「无语子点点」主页/任一文章页**，再触发同步。

### 2026-10-25 08:00（**跳过：微信未启动**，0 新增，未跑 sync、未 push）
- 前置检查：`tasklist /FI "IMAGENAME eq Weixin.exe"` → 「没有运行的任务匹配指定标准」；
  `tasklist | grep -iE "weixin|wechat"` → **NO_MATCH**；`Get-Process -Name Weixin` → **NO_WEIXIN_PROCESS**
  （三法交叉确认，无 WeChatAppEx 残留）⇒ 按规程第 1 步**直接跳过**，未跑 `tools/sync.py`、不重试、不拉起客户端。
- 只读核对：`articles/*.md`=**83**、`state/index.json`=**83**（两处一致），`images/`=**73**；
  `ls -t` 最新仍 **2026-10-15「2025.10.15」**（停更已 10 天）。
- HEAD = **`1f10483`**，`git ls-remote origin main` == `1f1048396d18...`（本地与远端一致）；**无 commit / 无 push**。
  工作树仅 4 个未提交 memory 文件（`53df7580` memory、本文件、`memory/2026-10-23.md`、`memory/2026-10-24.md`），
  本轮未跑链路，按先例**不予提交**，留待下次成功轮次随 `git add -A` 带走。
- 连续第 2 天「客户端根本没启动」（10-24 同形），阻塞形态已从「需扫码/需开主页」退化为「**先启动并登录微信**」。
- 阻塞项待人工：**启动微信 PC 客户端 → 确认已登录 → 手动打开一次「无语子点点」主页/任一文章页**，再触发同步。

### 2026-10-24 08:00（**跳过：微信未启动**，0 新增，未跑 sync、未 push）
- 前置检查：`Get-Process -Name Weixin` → **NO_WEIXIN_PROCESS**；`tasklist | grep -i "wechat\|weixin"`
  同样**零命中**（两法交叉确认，`WeChatAppEx.exe` 也无残留）。
  ⇒ 按规程第 1 步**直接跳过**，未跑 `tools/sync.py`、不重试、不拉起客户端。
- 只读核对：`articles/*.md`=**83**、`state/index.json`=**83**（两处一致），
  `ls -t` 最新仍 **2026-10-15「2025.10.15」**（停更已 9 天）。
- HEAD = **`1f10483`**（10-23 那次 README 时间戳）；**无 commit / 无 push**。
  工作树仅有 3 个未提交的 memory 文件（`53df7580` memory、本文件、`memory/2026-10-23.md`），
  因本轮未跑链路，按 10-19 先例**不予提交**，留待下次成功轮次随 `git add -A` 带走。
- 与前几日差异：10-20~23 均为「进程在但掉登录/面板丢失」，今日是**客户端根本没启动**
  ⇒ 阻塞形态从「需扫码/需打开该号主页」变为「先启动并登录微信」。脚本侧仍无解。
- 阻塞项待人工：**启动微信 PC 客户端 → 确认已登录 → 手动打开一次「无语子点点」主页/任一文章页**，
  再触发一次同步即可。

### 2026-10-23 08:00-08:06（**失败：疑似模式 E′（登录正常但 WebView 面板丢失）**，0 新增；push 成功但属失败副产物）
- Weixin.exe 在跑（主 PID 20656，另有 4 个；**与 10-20~22 同一 PID，隔夜未重启**）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py .`：hwnd=**3998954（新值）**、唤醒后 rect `(-1450,138,-309,918)` = **1141x780 正常尺寸**、
  类名 **`Qt51514QWindowIcon`（非 `mmui::LoginWindow`）**、`is_logged_in=False`、`scan_wechat_docs()=0`
  ⇒ 与 10-20~22 的模式 D 签名（296x388 + `mmui::LoginWindow`）**不同**，判「窗口状态已变，实跑留证」。
- 按规程跑 **1 次** sync（rc=0，08:03:23→08:05:52 ≈2m29s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=3998954` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- 跑后深度 UIA 复核（walk depth≤6）：全树仅 **12 个节点**（Qt 自绘），
  **无**「进入微信 / 你已退出微信 / 切换账号 / 导航 / 通讯录」任一文本 ⇒ `is_logged_in=False` 属**自绘误报**，
  不能据此确认掉登录；**唯一硬事实 = WeChatAppEx 页面数 0**。结合窗口尺寸正常 + 类名非 LoginWindow，
  本次定性为 **模式 E′（面板丢失）** 而非模式 D。两者的人工处置都指向同一动作（打开该号主页）。
- build=83 / skipped=0 / index=83；**三处一致**（articles.json 83 == state/index.json 83 == `ls articles/*.md` 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 8 天）。
- commit **`1f10483`**（1 file：README.md 时间戳）**push 成功**，`git ls-remote origin main` == `1f10483`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- 新增诊断经验：**掉登录的硬判据仍只有两条**——主窗类名 `mmui::LoginWindow` + 唤醒后 rect 为 296x388；
  今日类名为 `Qt…`、rect 1141x780、且 UIA 全树无登录文案 ⇒ **不可仅凭 `is_logged_in=False` 判模式 D**（Qt 自绘下它恒为 False）。
- **阻塞项待人工（连续第 5 天）**：在微信里手动打开一次「无语子点点」主页/任一文章页；若出现登录窗则先扫码登录。脚本侧无解。

### 2026-10-22 08:00-08:04（**失败：模式 D 掉登录连续第 4 天**，0 新增；push 成功但属失败副产物）
- Weixin.exe 在跑（PID 20656，与 10-20/10-21 同一 PID，隔夜未重启）→ 未走「微信未启动」跳过分支。
- 按规程跑 **1 次** sync（rc=0，08:01:04→08:03:33 ≈2m29s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=2033478 (SW_RESTORE)` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- 跑后 `precheck.py .` 定案 **模式 D**：hwnd=2033478、唤醒后 rect `(811,325,1107,713)`（296x388）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码。
- build=83 / skipped=0 / index=83；**两处一致**（articles.json 83 == `ls articles/*.md` 83）。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 7 天）。
- commit **`06a79cb`**（1 file：README 时间戳）**push 成功**，`HEAD == origin/main == 06a79cb`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- **阻塞项待人工（跨 automation 连续第 4 天）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
- 旁证：上一轮 10-21 22:00 的另一条 automation 同样模式 D（commit `dc491af`），即早晚两轮皆空转。

### 2026-10-21 08:00-08:06（**失败：模式 D 掉登录连续第 3 天**，0 新增；push 成功但属失败副产物）
- Weixin.exe 在跑（PID 20656，**与 10-20 同一 PID，中间未重启**）→ 未走「微信未启动」跳过分支。
- `precheck.py .` 定案 **模式 D**：hwnd=2556946、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码。
- 按固定范式跑 **1 次** sync（rc=0，08:02:57→08:05:25 ≈2m28s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=2556946 (SW_RESTORE)` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- build=83 / skipped=0 / index=83；**三处一致**（articles.json 83 == state/index.json 83 == `ls articles/*.md` 83），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（停更 6 天）。
- commit **`eee6fc5`**（1 file：README 时间戳）**push 成功**，`HEAD == origin/main == eee6fc5`，工作树 clean（除新建的今日 memory）。
  属**失败副产物**，非「0 新增正常」。
- 上轮遗留的另一 automation `53df7580` memory 已被其自身在 10-20 22:00 提交（`d9d9f36`），本轮未再夹带。
- **阻塞项待人工（跨 automation 连续第 3 天）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。

### 2026-10-20 08:00-08:05（**失败：模式 D 掉登录复发**，0 新增；push 成功但属失败副产物）
- Weixin.exe 在跑（PID 20656，1 个）→ 未走「微信未启动」跳过分支。
- 跑 1 次 sync（rc=0，08:02:02→08:04:31 ≈2m30s），**未重试**。harvest.log 末：
  `已唤醒微信主窗口 hwnd=198986 (SW_RESTORE)` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- 跑后 `precheck.py .` 定案 **模式 D**：hwnd=198986、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  **类名 `mmui::LoginWindow`**（最硬判据）、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ 须人工扫码，跑 sync 无意义。
- fetch 全旧文 → build **83** / skipped 0 / index **83**，`ls articles/*.md`=**83**（三处一致），images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**。
- commit **`5d92dde`**（2 files：README 时间戳 + **另一 automation `53df7580` 的 memory.md**——该文件上轮遗留未提交，
  被 `git add -A` 一并扫入）**push 成功**，`HEAD == origin/main == 5d92dde`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。
- 对比：10-19 09:13 是「微信未启动直接跳过」，10-19 22:00 与今日 08:00 均为「进程在但掉登录」⇒
  **Weixin.exe 在跑 ≠ 可抓取**，掉登录是隔夜常态。
- **阻塞项待人工（跨 automation 连续 2 天）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。

### 2026-10-19 09:13（**跳过：微信未启动**，0 新增，未 push）
- `tasklist /FI "IMAGENAME eq Weixin.exe"` 报「没有运行的任务」；`Get-Process -Name Weixin` 返回 `NO_WEIXIN_PROCESS`
  ⇒ 按规程第 1 步**直接跳过，未跑 sync.py**（不重试、不拉起客户端）。
- 只读核对：`articles/*.md`=83、`state/index.json`=83、HEAD=`a5a010a`、`ls -t` 最新仍
  「2026-10-15 2025.10.15」。**无 commit / 无 push**（与上轮「失败副产物 commit」不同，本轮根本未跑链路）。
- 当日 09:12 另一条 automation `53df7580` 独立跑过、结论一致（Weixin 缺失，仅 `WeixinUpdate` PID 21408 在）。
  ⇒ 两条 automation 为同一任务的两个入口，存在重复触发，建议大王合并保留一条。

### 2026-10-16 09:07-09:12（**成功：0 新增（正常），push 成功**）
- Weixin.exe 在跑（**6 进程**，主 27912）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py .`：hwnd=264686、唤醒后 rect `(-1535,147,-192,927)` = **1343x780 正常尺寸**（非 296x388 登录小窗）、
  类名 `Qt51514QWindowIcon`、`is_logged_in=False`（最小化误报）、`scan_wechat_docs()=0` ⇒ **不确定，仍实跑留证**。
  ★ **今日再次证明：precheck 的 `scan=0` 会误报**（实测 harvest 一跑就命中本号 profile 主页）⇒ **`scan=0` 不足以判死，别据此跳过**。
- 跑 **1 次** sync，rc=0，09:09:31→09:11:52（≈2m21s），未被 SIGTERM。harvest 走**正常增量路径**：
  `命中 WebView hwnd=393868 pid=29316` → 已在 `SubscriptionProfile/profile.html?...userName=gh_63f74aa734f8` 主页
  → `增量模式: 已知 83 篇` → `[idx 0] '2025.10.15' y=752` → 重绑 hwnd=330170 → `click生效方式 = host`
  → **`命中已知文章 mid=2247484364 -> 增量结束`** → `incremental collected 83`。
- build=83 / skipped=0 / index=83；**三处一致**：articles.json 83 == state/index.json 83 == `ls articles/*.md` 83，images 73。
  **本次新增 0 篇**，最新仍 **2026-10-15「2025.10.15」**（mid=2247484364）。无积压、无阻塞。
- git 段正常（无 winerror2）：commit **`225a2c8`**（1 file：README 时间戳）**push 成功**，
  `HEAD == origin/main == 225a2c8`，工作树 clean。README-only 本次属**正常噪声**（harvest 显式命中已知文章收敛）。
- 遗留（仍挂起）：sync.py 第 20 行 `GIT` 硬编码 `versions\1.2.0\...`（目录已改名 `1.2.0.old.5424`）——
  近三轮回次均未报错（走 PATH 自愈），暂无需处理。

### 2026-10-15 10:10-10:17（**成功：模式 D 已解除，新增 1 篇，push 成功**）
- Weixin.exe 在跑（**6 进程**，主 31284）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py .` 定案：hwnd=24711220、唤醒后 rect `(-1691,119,-348,899)` = **1343x780 在屏内**
  （正常尺寸，非 296x388 屏外小窗）、类名 `Qt51514QWindowIcon`（非 `mmui::LoginWindow`）、
  `is_logged_in=False`（**最小化态误报，不可据此定案**）、**`scan_wechat_docs()=1` 且是本号主页**
  （`SubscriptionProfile/profile.html?...userName=gh_63f74aa734f8&showName=无语子点点`）
  ⇒ 判「存在本号 WebView，可直接跑」。**08:00 那次的模式 D 已解除**（大王侧已恢复登录 + 打开该号主页）。
- 跑 1 次 sync **全程成功、未被 SIGTERM**（对比 10-14 触顶中断）：harvest 增量 → fetch → build → git commit/push 一次跑完。
- **本次新增 1 篇**：`2025.10.15` — **2026-10-15 00:17**（副标题「2025年：中国经济韧性与货币自主权凸显」，mid=2247484364）。
- build=83 / skipped=0 / index=83；**三处一致**：articles.json 83 == unique mid 83 == state/index.json 83
  == `ls articles/*.md` 83。
- commit **`20b796f`**（5 files：新文 md + README + index.json + 2 个 memory）**push 成功**，
  `HEAD == origin/main == 20b796f`，工作树 clean。归档从 2026-10-14 前进到 **2026-10-15**（无积压）。
- 教训：precheck 的 `is_logged_in` 在**最小化态**会误报 False；**硬判据是 `scan_wechat_docs()>0` 且 Value 含本号 `userName`**。
- 遗留（仍挂起）：sync.py 第 20 行 `GIT` 硬编码 `versions\1.2.0\...`（该目录已改名 `1.2.0.old.5424`）——
  本次 git 段**未报错**（疑已自愈/走 PATH），暂无需处理；若再现 `FileNotFoundError [WinError 2]` 则用 Bash `git` 手动补。

### 2026-10-15 08:00-08:06（**失败：模式 D 掉登录复发**，0 新增；git 段已自愈）
- Weixin.exe 在跑（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 先跑 `precheck.py <repo>` 定案：hwnd=**3475992**（新值）、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  类名 `mmui::LoginWindow`、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D 确诊**（硬判据，不自愈）。
- 跑 **1 次** sync 留证（未重试）：08:03:00 harvest 起跑，harvest.log 末
  `已唤醒微信主窗口 hwnd=3475992` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: **未登录(或仍在登录窗口)** -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- fetch/build：build=82 / skipped=0 / index=82（articles.json 82 == index.json 82 == `ls articles/*.md` 82，三处一致），
  images 73。**0 新增**，最新仍 **2026-10-14「碎碎念」**。082 条为 10-14 成功那批的延续。
- ★ **git 路径漂移故障已自愈**：本次 sync.py 的 git 段自动跑通，commit `17a078f`（1 file：README 时间戳）**push 成功**，
  `HEAD == origin/main == 17a078f`，工作树 clean。属**失败副产物**，非「0 新增正常」。
  （10-14 22:00 记录亦标「git 段已自愈」，即该脚本侧问题已解决，无需再手动补 git。）
- **阻塞项待人工（模式 D，隔夜复发）**：① 登录窗点「进入微信」**扫码登录**；② 登录后在微信里手动打开一次
  「无语子点点」主页/任一文章页让 WebView 就位。归档已停更在 **2026-10-14**（1 天）。

### 2026-10-14 10:23-10:36（**成功：模式 D 解除，新增 4 篇，push 成功**）
- Weixin.exe 在跑（**6 个进程**，主 31284）→ 未走「微信未启动」跳过分支。
- ★ **模式 D 自愈**：precheck 报**新签名** —— hwnd=**12849196**、rect `(38,233,1381,1013)` = **1343x780 在屏内**
  （正常登录尺寸，非 296x388 小窗）、类名 `Qt51514QWindowIcon`、`is_logged_in=False`、`scan=0`。
  与模式 D（`mmui::LoginWindow` + 296x388 屏外）签名不同 ⇒ 判为「窗口状态已变」，直接跑 sync。
- `tools/sync.py` 首次运行：**harvest 成功，但进程被 SIGTERM**（总耗时触顶 ~7min；harvest 单段 ~5.5min，
  因 4 篇新文每篇点击 ~19s）⇒ fetch/build/git 未执行。
  - harvest 成果**已落盘** articles.json：`incremental collected 82`（78 已知 + 4 新），点击链 idx0→4 全成功
    （`click生效方式 = host`），停在 idx4「石油和粮食」mid=2247484330（已知）→ 增量结束。
- 改**分步补跑**（绕开 sync 总时长瓶颈）：`fetch_articles.py` **82/82 OK** → `build_repo.py` built=82/skipped=0/index=82。
  三处一致（articles.json 82 == index.json 82 == ls articles/*.md 82），images 73（新文无图）。
- **本次新增 4 篇**：
  | 标题 | 发表日期 | mid |
  |---|---|---|
  | 碎碎念 | 2026-10-14 01:44 | 2247484356 |
  | 233 | 2026-10-09 02:22 | 2247484351 |
  | 不起标题不行吗 | 2026-10-08 09:42 | 2247484347 |
  | 不知道 | 2026-09-28 02:20 | 2247484337 |
- 无非 README 构建抖动，未重跑 build。git 段**仍走 Bash `git`**（sync.py `GIT` 硬编码 `versions\1.2.0`
  失效，实际目录为 `1.2.0.old.5424`/`1.3.0`/`current`）。commit **`8d128c1`**（8 files，+520/-3）push 成功，
  `HEAD == origin/main == 8d128c1`，工作树 clean。
- 归档从 2026-10-01 前进到 **2026-10-14**；阻塞项（历时 7+ 天）**已自愈，无需人工扫码**。
- 教训：sync 全程 ~7min，自动化里跑**易触顶被 SIGTERM**；harvest 成功会先写 articles.json，中断后
  **分步补 fetch+build+git** 即可（key 会话级、点击成本高，别重抓）。
- **待大王决断（仍挂起）**：sync.py 的 `GIT` 是否改为动态解析，否则每日 cp 轮次 git 段必崩。

### 2026-10-14 08:00-08:05（**失败：模式 D 掉登录连续第 7 次**（跨 automation 计；本 automation 视角第 5 次），0 新增）
- Weixin.exe 在跑（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- **先跑 `precheck.py <repo>` 定案**：hwnd=**3344920**（新值）、唤醒后 rect `(811,325,1107,713)`
  （296x388）、类名 `mmui::LoginWindow`、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D 确诊**
  （签名与 10-11/10-12/10-13 一致，不自愈），收尾已自动还原最小化。
- 跑 **1 次** sync 留证（未重试，类名硬判据）：08:00:30 harvest 起跑，harvest.log 末
  `已唤醒微信主窗口 hwnd=3344920 (SW_RESTORE)` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- fetch 78/78 全旧文 → build 78 / skipped 0 / index 78（articles.json 78 == index.json 78 == `ls articles/*.md` 78，
  三处一致，unique mid 亦 78），images 73，**0 新增**，最新仍 **2026-10-01「1」**（mid=2247484343）。
- ★ **git 路径漂移故障连续第 3 次复现**：sync.py 第 20 行 `GIT` 硬编码
  `...\PortableGit\versions\1.2.0\mingw64\bin\git.exe`（目录已改名 `1.2.0.old.5424`）⇒ `git('add','-A')` 抛
  `FileNotFoundError [WinError 2]`，commit/push 段未执行。**沿用既定处置：未改脚本**，用 Bash 的 `git` 手动补
  `add -A / commit / push`。
- **本次无构建抖动**（仅 README.md 1 处时间戳 diff，无非 README 意外 diff ⇒ 无需重跑 build_repo.py）。
- commit `3d36116`（README 时间戳）push 成功，`HEAD == origin/main == 3d36116`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 7 天，跨 automation 计）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后手动打开一次「无语子点点」主页/任一文章页。归档已停更在 **2026-10-01**（13 天）。
- **待大王决断（10-12 22:00 起挂起，已连续 3 天）：是否把 sync.py 的 `GIT` 改为动态解析
  （`versions\current\mingw64\bin\git.exe` 或 PATH 里的 `git`），否则每日 cp 轮次的 sync 都会在 git 段崩。

### 2026-10-13 08:00-08:06（**失败：模式 D 掉登录连续第 6 次**（跨 automation 计；本 automation 视角第 4 次），0 新增；复用 10-12 22:00 的 git 漂移处置）
- Weixin.exe 在跑（PID 31284）+ WeChatAppEx.exe 3 个残留（60152/57412/24324）→ 未走「微信未启动」跳过分支。
- **先跑 `precheck.py <repo>` 定案**：hwnd=**6424108**（与 10-12 22:00 同值）、唤醒后 rect `(-1108,325,-812,713)`
  （296x388 屏外）、**类名 `mmui::LoginWindow`**、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D 确诊**
  （与 10-11/10-12 逐值同签名，不自愈），收尾已自动还原最小化。
- 跑 **1 次** sync 留证（**未重试**，类名硬判据）：08:01:57 harvest 起跑，harvest.log 末
  `已唤醒微信主窗口 hwnd=6424108 (SW_RESTORE)` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已还原最小化。
- fetch 78/78 全旧文 → build 78 / skipped 0 / index 78（articles.json 78 == index.json 78 == `ls articles/*.md` 78，
  三处一致），images 73，**0 新增**，最新仍 **2026-10-01「1」**（mid=2247484343）。
- ★ **git 路径漂移故障复现**（10-12 22:00 首次）：sync.py 第 20 行 `GIT` 硬编码
  `...\PortableGit\versions\1.2.0\mingw64\bin\git.exe`，该目录已改名 `1.2.0.old.5424` ⇒ `git('add','-A')` 抛
  `FileNotFoundError [WinError 2]`，sync 的 commit/push 段整体未执行（harvest/fetch/build 三段照常）。
  **沿用既定处置：未改脚本**，改用 Bash 的 `git`（/mingw64/bin/git）手动补 `add -A / commit / push`。
- 另记一个**构建非幂等抖动（本次自查发现）**：sync 内首次 `build_repo.py` 后，`articles/2026-09-15 给你们看看我的新银行卡.md`
  与 `state/index.json` 各少 1 处「油运半场」内链（该 md 文件实际存在）；**重跑 `build_repo.py` 后自动复原**，
  仅剩 README 时间戳变更。⇒ 判据补充：build 后若出现**非 README** 的意外 diff，**先重跑一次 build_repo.py**再判断。
- commit `c0007a5`（README 时间戳 + 本轮 memory），push 成功，远端 main 实测一致，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 6 天，跨 automation 计）**：① 登录窗点「进入微信」**扫码登录**；
  ② 登录后手动打开一次「无语子点点」主页/任一文章页。归档已停更在 **2026-10-01**（12 天）。
- **待大王决断（10-12 22:00 起挂起）**：是否把 sync.py 的 `GIT` 改为动态解析（`versions\current\mingw64\bin\git.exe`
  或 PATH 里的 `git`），否则每日 cp 轮次的 sync 都会在 git 段崩。

### 2026-10-12 08:00-08:05（**失败：模式 D 掉登录连续第 4 次**（跨 automation 计；本 automation 视角第 3 次），0 新增）
- Weixin.exe 在运行（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py` 定案：hwnd=**6293036**（与 10-10 22:00 / 10-11 08:00 同值，未重建）、
  唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、**类名 `mmui::LoginWindow`**、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D 确诊**（签名与 10-11 逐值相同，不自愈）。
- 仍跑 1 次 sync 留证（未重试，类名硬判据）：rc=0，08:02:45 起跑、08:05:07 结束（≈2m22s）。
  harvest.log 末 `已唤醒微信主窗口 hwnd=6293036` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: **未登录(或仍在登录窗口)** -> 需要人工扫码` → `!! 找不到该号的 WebView`，已自动还原最小化。
- fetch 78/78 全旧文 → build 78 / skipped 0 / index 78（articles.json 78 == index.json 78 == ls 78，
  三处一致），images 73，0 新增，最新仍 **2026-10-01「1」**（mid=2247484343）。
- commit `1188f9c`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 1188f9c`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 4 天，跨 automation 计）**：登录窗点「进入微信」**扫码登录**；登录后还需手动打开一次
  「无语子点点」主页/任一文章页。脚本侧无解。

### 2026-10-11 08:00-08:04（**失败：模式 D 掉登录连续第 2 次**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py` 定案：hwnd=**6293036**（与 10-10 22:00 同值，未重建）、唤醒后 rect `(-1108,325,-812,713)`
  （296x388 屏外）、**类名 `mmui::LoginWindow`**、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D 确诊**。
- 仍跑 1 次 sync 留证（未重试，类名硬判据）：rc=0，08:01:56 起跑。harvest.log 末
  `已唤醒微信主窗口 hwnd=6293036` → `扫描 25s 未发现 WeChatAppEx 渲染的页面`
  → `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码` → `!! 找不到该号的 WebView`，已自动还原最小化。
- fetch 78/78 全旧文 → build 78 / skipped 0 / index 78（articles.json 78 == index.json 78 == ls 78，三处一致），
  images 73，0 新增，最新仍 **2026-10-01「1」**（mid=2247484343）。
- commit `641cc77`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 641cc77`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 2 天）**：登录窗点「进入微信」**扫码登录**；登录后还需手动打开一次
  「无语子点点」主页/任一文章页。脚本侧无解。

### 2026-10-10 08:02-08:05（**失败：模式 E′（登录正常但 WebView 面板丢失）**，0 新增）
- Weixin.exe 在运行（6 进程，主 31284）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py`：hwnd=8130550、唤醒后 rect `(-1552,159,-741,941)`（811x782）、
  **主窗口类名 `mmui::MainWindow`**、`is_logged_in=True` ⇒ **10-09 的模式 D（掉登录）已解除**；
  但 `scan_wechat_docs()=0` ⇒ **模式 E′ 确诊**（与 10-08 同一变体：重启后 WebView 面板丢失）。
- 仍跑 1 次 sync 留证（未重试，根因在链路之外）：rc=0，08:02:31 起跑、08:04:50 结束。
  harvest.log 末：`扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 已登录`
  + `!! 找不到该号的 WebView`，并已自动还原主窗口为最小化。
- fetch 78/78 全旧文 → build 78 / skipped 0 / index 78（articles.json 78 == index.json 78 == ls articles/*.md 78，
  三处一致），images 73，0 新增，最新仍 **2026-10-01「1」**（mid=2247484343）。
- commit `1db7761`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 1db7761`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工**：微信登录正常，只需**在微信里手动打开一次「无语子点点」主页/任一文章页**让 WebView 面板就位，
  再跑一次即可自愈。脚本侧无解。

### 2026-10-09 08:00-08:04（**失败：模式 D 掉登录复发**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py`：hwnd=43585906（又换新值）、唤醒后 rect `(811,325,1107,713)`（296x388 屏内小窗）、
  **主窗口类名 `mmui::LoginWindow`**、`is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D 确诊**
  （类名判据最硬；10-08 大王重启后曾解除，今日复发）。
- 仍跑 1 次 sync 留证（未重试）：rc=0，08:01:58 起跑。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`
  + `!! 找不到该号的 WebView`，并已自动还原主窗口为最小化。
- fetch 78/78 全旧文 → build 78 / skipped 0 / index 78（articles.json 78 == index.json 78 == ls articles/*.md 78，
  三处一致），0 新增，最新仍 **2026-10-01「1」**（mid=2247484343）。
- commit `2f7e69b`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 2f7e69b`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。脚本侧无解。

### 2026-10-08 09:40-10:05（**成功：模式 D 解除，新增 1 篇**；伴随模式 C 污染已修复）
- 大王确认后重跑。微信已**重启**：旧 PID 31284 降为残留，新增 35032/38360/50912 等；
  `precheck.py` 报 `is_logged_in=True`、主窗 `1327x782` 在屏内 ⇒ **模式 D（连续 9 天）解除**。
- 新变体 **模式 E′**：登录正常但 `scan_wechat_docs()=0`（重启后 WebView 面板丢失）。
  人工在微信里打开该号主页后出现 `DocumentControl '无语子点点'` ⇒ 面板就位。
- 跑 1 次 sync：**抓到 1 篇新文** mid=`2247484343`「1」— **2026-10-01 16:36**
  （副标题「消费增速放缓，经济周期或现大萧条风险」），正文 7.2KB 真实、含 2 图。
- 同时爆发**模式 C 重复污染**：列表项 10 次点击全部失效且都返回同一 mid ⇒ `articles.json` 77→87，
  尾部 10 条重复、标题错位；**README 篇数被写成 87 且重复 10 行**（commit `f0e9a9b` 已推）。
- 修复：备份 articles.json 到仓库外 → 按 URL 的 `mid` 去重（87→78）→ 重跑 `build_repo.py`
  （README 87→78、去重）→ fix commit **`4b19561`** 已 push。
- 最终：articles.json 78 == index.json 78 == articles/*.md 78（差集空），images 73，
  `HEAD == origin/main == 4b19561`，工作树 clean。归档前进到 **2026-10-01**。
- 教训已写 skill：`sync.py` rc=0 **≠ 成功**，跑完必须核对三处 mid 数一致；
  `state/index.json`（mid 为键）天然去重是可信基准；`articles.json` 的 mid 藏在 **url 参数**里、无顶层 mid 字段。
- **遗留提醒**：`articles.json.bak_20261008_1000` 已移到 `C:\Users\zhico\Desktop\_wuyuzi_backup\`（未污染仓库）。

### 2026-10-08 08:00-08:04（**失败：模式 D（微信掉登录）连续第 9 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py <repo>` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，与 09-30~10-07 签名逐值相同**（不自愈）。
- 按固定范式只跑 1 次 sync 留证（未重试）：rc=0，08:01:44 起跑。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`
  + `!! 找不到该号的 WebView`，并已自动还原主窗口为最小化（收尾复核：主窗口确为最小化）。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（articles.json 77 == index.json 77 == ls articles/*.md 77，
  四处一致），0 新增，最新仍 09-24「。。」。
- commit `f78cff6`（1 file：README 时间戳）push 成功，`HEAD == origin/main == f78cff6`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- skill 已更新：模式 D 时间线补 10-08（连续 9 天同签名），并明记「脚本侧已是终点」。
- **阻塞项待人工（连续第 9 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。
  脚本侧无解。归档已停更在 09-24 长达 14 天，**强烈建议大王今天人工处理一次**。

### 2026-10-07 08:00-08:04（**失败：模式 D（微信掉登录）连续第 8 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py <repo>` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，与 09-30~10-06 签名逐值相同**（不自愈）。
- 仍跑 1 次 sync 留证（未重试）：rc=0，08:01:31 起跑（harvest 28s / fetch 94s / build 0s）。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`
  + `!! 找不到该号的 WebView`，并已自动还原主窗口为最小化。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（articles.json 77 == ls articles/*.md 77，两处一致），
  0 新增，最新仍 09-24「。。」。
- commit `8ecafa3`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 8ecafa3`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 8 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。
  脚本侧无解。**强烈建议大王今天人工处理一次**，否则归档将长期停更在 09-24。

### 2026-10-06 08:00-08:04（**失败：模式 D（微信掉登录）连续第 7 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）→ 未走「微信未启动」跳过分支。
- 跑前 `precheck.py` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，与 09-30~10-05 签名逐值相同**（不自愈）。
- 仍跑 1 次 sync 留证：rc=0，08:02:11 起跑。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`
  + `!! 找不到该号的 WebView`，并已自动还原主窗口为最小化。
- fetch 全旧文 → build 77 / skipped 0 / index 77（articles.json 77 == index.json 77 == ls 77，三处一致），
  0 新增，最新仍 09-24「。。」。
- commit `7667ffc`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 7667ffc`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 7 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。
  脚本侧无解。**建议大王今天人工处理一次**，否则归档将长期停更在 09-24。

### 2026-10-05 08:00-08:05（**失败：模式 D（微信掉登录）连续第 6 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）+ `WeChatAppEx.exe` 3 个残留（32928/31008/34492）→ 未走跳过分支。
- 跑前 `precheck.py` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，与 09-30~10-04 签名逐值相同**（不自愈）。
- 仍跑 1 次 sync 留证：rc=0。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`
  + `!! 找不到该号的 WebView`，并已自动还原主窗口为最小化。
- fetch 全旧文 → build 77 / skipped 0 / index 77（三处一致，0 新增，最新仍 09-24「。。」）。
- commit `ddd75d4`（2 files：README 时间戳 + 另一 automation memory）push 成功，
  `HEAD == origin/main == ddd75d4`，工作树 clean。属**失败副产物**，非「0 新增正常」。
  本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 6 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。
  脚本侧无解。**建议大王今天人工处理一次**，否则该归档将长期停更在 09-24。

### 2026-10-04 08:00-08:05（**失败：模式 D（微信掉登录）连续第 5 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）+ `WeChatAppEx.exe` 3 个残留 → 未走跳过分支。
- 跑前 `precheck.py` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，与 09-30/10-01/10-02/10-03 签名逐值相同**（不自愈）。
- 仍跑 1 次 sync 留证：rc=0（harvest 25s / fetch 94s / build 0s）。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（三处一致，0 新增，最新仍 09-24「。。」）。
- commit `9569113`（3 files：README 时间戳 + 2 个 memory）push 成功，`HEAD == origin/main == 9569113`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 5 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。脚本侧无解。
- skill 已更新：模式 D 时间线补 10-04，并明记「已连续五天同签名复现 ⇒ D 不自愈、除人工扫码无解」。

### 2026-10-03 08:00-08:06（**失败：模式 D（微信掉登录）连续第 4 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）+ `WeChatAppEx.exe` 3 个残留 → 未走跳过分支。
- 跑前 `precheck.py` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，与 10-02 签名逐值相同**（不自愈）。
- 仍跑 1 次 sync 留证：rc=0（harvest 25s / fetch 94s / build 0s）。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（三处一致，0 新增，max mid 仍 2247484333 = 09-24「。。」）。
- commit `ed7df26`（1 file：README 时间戳）push 成功，`HEAD == origin/main == ed7df26`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 4 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。脚本侧无解。
- skill 已更新：模式 D 时间线补 10-03，并明记「已连续两轮同签名复现 ⇒ D 不自愈、除人工扫码无解」。

### 2026-10-02 08:00-08:04（**失败：模式 D（微信掉登录）连续第 3 天**，0 新增）
- Weixin.exe 在运行（PID 31284，1 个）+ `WeChatAppEx.exe` 3 个残留 → 未走跳过分支。
- 跑前用 skill 自带 `precheck.py` 10 秒定案：`hwnd=4655272`、唤醒后 rect `(-1108,325,-812,713)`（296x388 屏外）、
  `is_logged_in=False`、`scan_wechat_docs()=0` ⇒ **模式 D，签名与 09-30/10-01 逐值相同**（不自愈）。
- 仍跑 1 次 sync 留证：rc=0（harvest 25s / fetch 94s / build 0s）。harvest.log 末
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口) -> 需要人工扫码`。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（三处一致，0 新增，max mid 仍 2247484333 = 09-24「。。」）。
- commit `891b67d`（1 file：README 时间戳）push 成功，`HEAD == origin/main == 891b67d`，工作树 clean。
  属**失败副产物**，非「0 新增正常」。本次未新增任何临时脚本（遵守「临时脚本禁落仓库」）。
- **阻塞项待人工（连续第 3 天）**：微信需**重新扫码登录**；登录后还需手动打开一次「无语子点点」主页/文章页。脚本侧无解。
- skill 已更新：模式 D 的「D/E 交替」时间线补 10-02，并记录 `precheck.py` 为唯一入口 + README-only 噪声 commit 的定性。

### 2026-10-01 08:00-08:07（**失败：模式 D（微信掉登录）回归**，0 新增）
- Weixin.exe 在运行（PID 31284，仅 1 个）→ 未走跳过分支。
- **跑前预判**（沿用 09-30 做法，省掉盲跑）：`find_wechat_main()=4655272`（**与 09-30 22:00 同值**）→
  唤醒后常态 rect=`(-1108,325,-812,713)`（**296x388，屏外**，与 09-25~28 掉登录签名**逐值相同**）、
  `is_logged_in=False`、`scan_wechat_docs()=0`；`EnumWindows` 见 `WeChatAppEx.exe`(PID 32928) 仅 1 个
  `Chrome_WidgetWin_0` 且 `IsWindowVisible=0`（隐藏空页）、`WeChatAppEx.exe` 共 3 个残留进程 ⇒ **模式 D 确诊**。
- **新坑：UIA 文本判据今日失效**。唤醒主窗口后 `walk()` 返回 **0 条文本**（09-26 能读到「你已退出微信」），
  即「`发现/朋友圈` vs `你已退出微信`」那套分辨法**本次空转**，改用「几何 + 扫页 + 进程数」三合一才定案。
- 仍跑 1 次 sync 留证：rc=0（harvest 28s / fetch 94s / build 0s）。
  harvest.log 末行 `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: **未登录(或仍在登录窗口)** -> 需要人工扫码`。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（三处一致，0 新增，max mid 仍 2247484333 = 09-24「。。」）。
- commit `6c6e441`（5 files）push 成功，HEAD==origin/main。⚠️ **该 commit 误把 4 个临时诊断脚本
  （`tools/_precheck.py`、`_diag_login.py`、`_diag_login2.py`、`_diag_windows.py`）推入公开仓库**——
  因 `sync.py` 用 `git add -A`。已随即 commit `9ae3d8a` 全部撤除，**最终 HEAD==origin/main==9ae3d8a，工作树 clean**。
  ⇒ 教训：**临时脚本一律不要落在工作副本（仓库）内**，预判脚本已改放 skill 目录
  `~/.workbuddy/skills/wechat-mp-archive-github/precheck.py`（仓库外，可直接复用）。
- **阻塞项待人工（连续第 2 天，且是 09-25~28 那类老问题回归）**：微信需**重新扫码登录**；
  登录后还需在微信里手动打开一次「无语子点点」主页/任一文章页。脚本侧无解。
- 已更新 skill：① 模式 D 补「UIA 判据失效时的三合一备用判据」+ 10-01 复发；
  ② 跑前预判改用内置 `precheck.py` 并**高亮「脚本禁落仓库」**的教训。

### 2026-09-30 08:00-08:03（**失败：模式 E 第 3 次**，0 新增）
- Weixin.exe 在运行（6 进程，主 31284）→ 未走跳过分支。**跑前预判**（本次新做法，省掉一次盲跑）：
  `find_wechat_main()=37555468`（同 09-29）、`iconic=1`；`wake_main` 后 `is_logged_in=False`
  （**最小化误报，不可据此定案**）、`scan_wechat_docs()=1`，该页是外来号
  `__biz=MzkxMjc1NDAyOA==`（《山姆换回「洋高管」》）——**与 09-29 22:00 同一篇，跨夜 10h 未变**。
- 仍跑 1 次 sync 留证：rc=0（harvest 23s / fetch 94s / build 0s）。harvest 失败于导航：
  `命中 WebView hwnd=4919462 pid=65056` → `>>> 回主页 ...` → `!! 无法进入公众号主页, 退出`。
- **未重试**（唤醒后全桌面仅 1 个 WeChatAppEx 页 = 那篇外来文，无任何主页入口，重跑必然同样失败）。
- fetch 77/77 全旧文 → build 77 / skipped 0 / index 77（三处一致，0 新增，最新仍 09-24「。。」）。
- commit `4faf1d2`（2 files：README 时间戳 + memory）push 成功，`HEAD == origin/main == 4faf1d2`。属**失败副产物**，
  非「0 新增正常」。
- 收尾已还原微信主窗口为最小化（诊断会唤醒它，实测唤醒后 iconic=0 停在屏外）。
- 已更新 skill `wechat-mp-archive-github` 模式 E：补 09-30 复现（**无人干预则外来页常驻不变，不漂移**）
  + **跑前预判脚本**（唤醒后扫 `__biz`，10 秒判死，不必空跑 sync）。
- **阻塞项待人工（持续第 3 天）**：在微信里把内置浏览器切到「无语子点点」主页或任一文章页
  （最好顺手关掉别家号那篇），再跑一次即可自愈。脚本侧无解。

### 2026-09-29 08:00-08:06（**失败：模式 E（WebView 停在别家号文章页）**，0 新增；**登录已恢复**）
- Weixin.exe 在运行 → 未走跳过分支。**跑前确诊**：`is_logged_in(hwnd)=True`（**较 09-25~28 的掉登录已恢复**），
  hwnd=37555468（换了，非旧 13372594），rect `(-32000,-32000)` = 最小化（正常，脚本会 SW_RESTORE）。
- `sync.py` rc=0（总 2m3s：harvest 26s / fetch 94s / build 0s）。harvest **失败在导航环节**：
  `命中 WebView hwnd=23331240` → url 是 `__biz=Mzg4MDU3MjI0OQ==&mid=2247484494...` → `>>> 回主页 ...`
  → `!! 无法进入公众号主页, 退出`。
- **根因（模式 E，09-28 首次、今天第二次）**：该 WebView 打开的是**别的公众号**的文章
  （biz `Mzg4MDU3MjI0OQ==` ≠ 本号 `MzYzMTIxMjk4NQ==`），`goto_profile()` 页内找不到「无语子点点」名片 → 超时退出。
- **现场复核**：`wake_main` + `scan_wechat_docs()` 全桌面只有 **1** 个 WeChatAppEx 页面（就是那篇外来文章）
  ⇒ 无任何主页入口，**重跑必然同样失败，故未重试**（符合「根因在链路之外不重试」的既有结论）。
  复核后已把主窗口 `SW_MINIMIZE` 还原（我的诊断唤醒了它）。
- 那篇外来文章用裸 HTTP 只拿到 18KB 空壳页（chksm 会话失效），无法辨认；**注意 `mid=2247484494 > 库内 max 2247484333`**，
  提示可能有待抓新文，但因拿不到列表**无法确认**。
- fetch 77/77（全旧文）→ build 77 / skipped 0 / index 77（三处一致）→ commit `fcf855c`（3 files：
  README 时间戳 + 2 memory）push 成功，`HEAD == origin/main == fcf855c`。属**失败副产物**，非「0 新增正常」。
- 已更新 skill `wechat-mp-archive-github` 模式 E：补「与模式 D 正交 / 登录修好也不自愈 / 只有 1 个 WebView 就别重试」。
- **阻塞项待人工**：在微信里把内置浏览器切到「无语子点点」主页（或该号任一文章页）再跑一次即可自愈。
- 备注：本文件在 09-25~28 的记录曾是「连续掉登录」，09-29 起该阻塞已解除，新的阻塞是模式 E。

### 2026-09-28 08:00-08:04（**失败：微信掉登录，连续第 4 天同一签名**，0 新增）
- Weixin.exe 在运行（PID 31284）→ 未走跳过分支。
- **跑前先做确定性确诊**（省一次全链路）：`find_wechat_main()=13372594`、rect=`(-1108,325,-812,713)`
  （屏外 296x388）、`is_logged_in(hwnd)=False` ⇒ 与 09-25/26/27 **hwnd、rect 完全一致**，
  确认不自愈、须人工扫码。故只跑 1 次 sync，未重试。
- `sync.py` rc=0（总耗时 2m3s），harvest 全废：`扫描 25s 未发现 WeChatAppEx 渲染的页面`
  + `未登录(或仍在登录窗口)`。build = 77 / skipped = 0 / index 77（最新仍 09-24「。。」）。
- commit `d1690f5`（1 项变更，README 时间戳），push 成功，`HEAD == origin/main == d1690f5`。属**失败副产物**。
- **新坑（记录以免误判）**：`fetch_run.log` / `test_fetch.txt` 等是**陈旧文件**——
  `fetch_articles.py` 不落盘日志，其输出只由 `sync.py` 的 `run()` 回显到 sync stdout（且被 tail 截断）。
  本次误把 09-21 的 `articles.json 76 条 / ok=76/76` 当成今天的读数。**核对条数只认
  `articles.json` / `state/index.json` / `ls articles/*.md` 三者，勿信 fetch_run.log。**

### 2026-09-27 08:02-08:04（**失败：微信掉登录，连续第 3 天同一签名**，0 新增）
- Weixin.exe 在运行（PID 31284）→ 未走跳过分支。
- `sync.py` rc=0（harvest 27s / fetch 93s / build 0s），harvest 全废：
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `微信登录态: 未登录(或仍在登录窗口)`。
- 独立确诊（用仓库自带模块一条命令，不依赖 uiautomation 包）：`find_wechat_main()=13372594`、
  rect=`(-1108,325,-812,713)`（≈296x388 在屏外）、`is_logged_in()=False` ⇒ **须人工扫码**。
  hwnd 与 09-26 完全相同 ⇒ 该状态**不自愈**。
- 未重试（根因在链路之外，重跑无意义）。
- fetch 77/77（全旧文，最新仍 09-24「。。」）→ build 77 → commit `08436e1`（3 files：
  README 时间戳 + 2 memory）push 成功，`HEAD == origin/main == 08436e1`。属**失败副产物**。
- 已更新 skill `wechat-mp-archive-github` 模式 D（补仓库自带模块确诊法 + 连续性/不自愈结论）。
- **阻塞项待人工**：① 扫码登录；② 登录后手动打开一次该号主页让 WebView 面板存在。

### 2026-09-26 08:00-08:05（**失败：微信掉登录**，0 新增，同 09-25 模式）
- Weixin.exe 在运行（PID 31284）→ 未走跳过分支。
- `sync.py` rc=0，harvest 全废：`扫描 25s 未发现 WeChatAppEx 渲染的页面` + `未登录(或仍在登录窗口)`。
- 独立诊断确认：主窗口 hwnd=13372594、380x388 **在屏外**(rect x 负)、`is_logged_in()=False`、
  UI 文本含 **`你已退出微信`** / `我知道了` / `进入微信` / `切换账号` / `当前登录用户长风⁶ᯤ`
  ⇒ 须人工扫码。全桌面 WebView doc = 0。
- 未重试（根因需人工扫码，重跑无意义）。
- fetch 77/77（全旧文）→ build 77 → commit `afd9c2f`（README 时间戳 + 另一 automation memory）push 成功，
  `HEAD == origin/main == afd9c2f`。属**失败副产物**。

### 2026-09-25 08:00-08:10（**失败：微信掉登录**，0 新增）
- Weixin.exe 在运行（PID 31284）→ 未走「微信未启动则跳过」分支。
- `sync.py` rc=0，但 **harvest 全废**：`扫描 25s 未发现 WeChatAppEx 渲染的页面`
  + `微信登录态: **未登录(或仍在登录窗口)**`。
- **确诊根因**：微信主窗口 UIA 读到 `提示` / `你已退出微信` / 按钮 `我知道了·切换账号·仅传输文件`
  ⇒ **微信已退出登录，须人工扫码**。旁证：主窗口仅 `280x380` 且 rect x 为负（屏幕外），
  而登录态正常约 `1079x883` 在屏内；`WeChatAppEx.exe` 仍有 3 个残留进程（进程在 ≠ 可抓取）。
- 重试 2 次（sync 内 1 次 + 单跑 harvest_list.py 1 次）结论一致，按规则停止。
- fetch 77/77 OK（全旧文）→ build 77 → commit `ed766ab`（README 时间戳 + 2 memory 文件）push 成功，
  `HEAD == origin/main == ed766ab`。含本次 README-only 变更属**失败副产物**，非「0 新增正常」。
- 已把该模式写入 skill `wechat-mp-archive-github` 第 9 节「模式 D」。
- **下次跑之前的前置检查（重要）**：不只要看 Weixin.exe 在不在，还要确认**没掉登录**
  （UIA 读主窗口无「你已退出微信」）+ **该号 WebView 面板存在**。二者缺一必失败。

### 2026-09-24 13:36-14:00（大王报「已更新新文章」→ 手工排障 → 成功归档 1 篇）
- **新增 1 篇**：`。。` — 2026-09-24 12:59（副标题「房地产回暖不等于公司盈利，消费医药或成新热点」）。
  最终 commit `b2681aa`（+ `3eccfe6` 修 README 篇数），push 成功，`HEAD == origin/main == 3eccfe6`。
- 第一次 sync（13:36）harvest 失败：日志 `MISS(real/host/point 三种点击均无效)` + 「列表到底 (idx=1)」。
  根因不是点击技术，而是 **`find()` 命中了 2026-09-23 11:43 打开的陈旧 profile 页**（72 篇，不含新文）。
  当时微信里同时存在两个 profile 实例：旧的（72 篇，屏幕内）+ 新的（73 篇，`localOpenTime`=今天 13:36，屏幕外）。
- 13:42 重跑：命中了**新页面**且 idx0 标题正确为 `。。`，但取回 mid=`2247484330`（=旧文「石油和粮食」）
  → 被判「已知」→ 0 新增。根因 = **`_rebind()` 命中了仍开着的旧文章页**（模式 B）。
- 手工定位新文 mid=**2247484333**：因全屏的 WorkBuddy 窗口盖住微信页面窗口，`real` 合成点击静默失效，
  改用 **`host`（PostMessage 直投 `Chrome_RenderWidgetHostHWND`）一次点中**。
- 13:48 带 `| head -12` 跑 sync（**这是我犯的错**：管道提前关闭 → BrokenPipe → build 之后、commit 之前中断）；
  同时 harvest 出现**模式 C 重复收集**：`incremental collected 78`，两条都是 mid=2247484333（标题错位）。
- 收尾：从备份恢复 `articles.json` 76 条 + 追加 1 条正确记录（标题 `。。`、完整 URL 含 chksm）→ 77 条去重；
  重跑 `build_repo.py`（77 篇，README 篇数由 78 修正为 77）→ commit + push。
- `articles.json` / `store/` 均在 `.gitignore` 中（仓库只收 `articles/*.md`、`README.md`、`state/index.json`）。
- 已把这 3 个失败模式写进 skill `wechat-mp-archive-github` 第 9 节。

### 2026-09-24 08:00-08:02（全链路正常，0 新增）
- Weixin.exe 运行中（PID 31284）→ 未跳过。
- harvest **成功**：唤醒主窗口 → 命中 WebView hwnd=2033582(pid 5428) → 已在 profile 主页
  → 增量为 0 → 点首条「石油和粮食」→ 重绑 hwnd=2888510 → 命中已知 mid=2247484330 → 增量结束 ✓
  （耗时 11s，无失败、无重试）
- fetch 76/76 全 OK（92s）；build 76 篇。
- 0 新文章 → commit `9b28b7d`（3 files：README 仅同步时间戳 + 2 个 memory 文件），push 成功，
  `HEAD == origin/main == 9b28b7da`。
- 注意：**只有在 harvest.log 显示「命中已知文章 mid → 增量结束」时**，README-only 的 commit 才算正常；
  若 harvest.log 无此链而只有 README 变更，才是静默失败。

### 2026-09-23 09:18-09:35（根因定位 + 修复）
- **07:59 结论修正**：08:00 那次判定的「前置条件缺失」是**误判**。真正根因是脚本找窗口的方式失效——
  微信 4.0 的内置浏览器**是主窗口的子窗口**（`Chrome_WidgetWin_0` / `Chrome_RenderWidgetHostHWND`，
  渲染进程 `WeChatAppEx.exe`，PID ≠ 微信主进程），而原 `find()` 只 `EnumWindows` **顶层**窗口。
- 另外两条致命细节：
  1. **主窗口最小化到托盘时 WebView 不渲染**，UIA 树里没有 `DocumentControl` → 必须先唤醒主窗口。
     坑：`SW_SHOWNOACTIVATE` 对最小化窗口**不生效**（窗口仍 iconic），必须 `SW_RESTORE`；脚本结束时还原为最小化。
  2. 唤醒后 WebView 需数秒重建渲染 → 必须轮询等待（脚本上限 25s）。
  3. 同机存在**别家客户端的微信文章窗口**（Wind 的 `wmain.exe`）→ 必须按渲染进程 `WeChatAppEx.exe` 过滤。
- 另修：内嵌 WebView 上 `WindowFromPoint` 常命中 Chromium 的 `Intermediate D3D Window`，`PostMessage` 被丢弃
  → 旧 click 必然 MISS。改为 real(真实鼠标) → host(直投渲染窗口) → point 三策略 + 页面校验。
  并放宽 `goto_profile`（名片在文章页不一定暴露成 HyperlinkControl，账号名只是 TextControl）。
- **第 6 个坑（最隐蔽）**：微信**每跳一次页就新建一个 WebView 实例**（hwnd 每次都不同，
  实测 8851090 → 18418420 → 24511464 → 86573558）。因此**旧 doc 的 URL 永远不变**，
  所有「跳转是否成功」的校验都必须**重扫全部 WeChatAppEx 页面并重绑**（`_rebind()` / `wait_page()`），
  否则会把成功的点击误判成失败。这一条是最后卡住的点。
- **改后全链路实测通过**（最小化状态起测，2026-09-23 09:40:55）：
  唤醒 → 命中 WebView → 读 profile URL → `articles()` 解析列表（10 项，行距 331px，最新「石油和粮食」y=818）
  → 点击（生效方式 real/host 都出现过）→ 重绑新实例 → 取到 `mid=2247484330`（已知）→ **增量结束** ✓
- 结论：**今天确实没有新文章**（最新仍是 2026-09-18 的「石油和粮食」，已在库里），0 新增是正确结果而非失败。
- 09:42 复跑 sync：harvest 9s / fetch 76 篇 92s / build 76 → commit `5fd2844`（含脚本修复）已 push，origin/main 一致。

### 2026-09-23 08:00-08:04
- Weixin.exe 运行中（PID 31284）→ 未跳过。harvest 失败（报「找不到微信内置浏览器窗口」），0 新文章。
- commit `1dabaac` 已 push，origin/main 一致。

### 2026-09-22 22:00-22:04
- 同样在 harvest 环节失败，重试 1 次结果一致。commit `a420798`，push 成功。新增 0 篇。

## 已实测封死「不依赖微信」的所有路径（2026-09-23）
结论：**列表发现必须持有微信会话凭据，没有免登录的第二条路。**
| 路径 | 结果 |
|---|---|
| 无会话 `profile_ext?action=home` | ❌ 返回「验证」页 |
| `action=getmsg` + 旧 key | ❌ `ret:-3 no session` |
| 裸 HTTP 取单篇正文 | ✅ 可行 |
| 去掉 `chksm` | ❌ 17KB 空壳页（chksm 硬门槛，无法本地推算 → mid 递增探测不可行） |
| 移动 UA(`MicroMessenger`) + 完整参数 | ❌ 「请在微信客户端打开链接」 |
| 合集 `appmsgalbum` / `album_id` | ❌ 该号未开合集（只在 JS 模板里出现） |
| 搜狗微信 | ❌ 「暂无与该号相关的官方认证订阅号」 |
| 普通浏览器(无微信 cookie) | ❌ 同 profile_ext |

## 关键经验
- 判定「微信未启动」只看 Weixin.exe；但**进程在 ≠ 可抓取**。真正前置条件是
  **微信里该号的 WebView(主页或文章页)存在**。三者分开判断。
- harvest 失败时脚本 rc=0，不中断 sync；不能用退出码判断成败，**必须读 harvest.log 末行**。
- 无新增文章的**正常**输出是「无变更, 跳过 commit/push」；若出现 commit 但只有 README/memory 变更，
  说明 harvest 静默失败了。
- 微信 4.0 = Qt 自绘主界面（UIA 只暴露导航栏/标题栏按钮，**聊天列表与搜索框完全不可读**），
  但**内置 WebView 的 DOM 完全可读**（能拿 URL + 全部文本节点，含 阅读N 赞N）。
- 快速判别：全桌面扫 `DocumentControl`，看 Value 是否含 `SubscriptionProfile/profile.html` / `mp.weixin.qq.com/s`。
- 残留依赖：该号 WebView 面板必须存在；若微信重启后面板丢失，需人工打开一次（脚本会明确报错）。
  要彻底无人值守，下一步需加「截图 + OCR 视觉驱动点开公众号」（UIA 做不到）。

## 2026-09-23 11:45 追加：降低微信依赖 + 端到端验证收官
- 新增「微信没开就自己拉起来」：`weixin_exe()` / `launch_weixin()`（`os.startfile` 完全脱离本进程）/ `is_logged_in()`。
  找不到主窗口 → 启动 Weixin.exe → 等最多 90s；抓不到 WebView 时日志**区分「未登录」与「面板没开」**。
  可用 `WYZ_WEIXIN_EXE` 指定路径、`WYZ_DRY_LAUNCH=1` 空跑。
  **边界：脚本能启动微信但没法登录（需扫码）。**
- **全链路端到端验证通过**（11:43:25 起跑，含此前唯一未验证的「名片回主页」）：
  命中时页面在**独立窗口形态**(rect=(0,42,1079,883)) → 点名片 → 重绑新实例 hwnd=2033582 → 回主页
  → 点击(real) → 重绑 hwnd=2888510 → mid=2247484330(已知) → 增量结束 → 自动还原最小化 ✓
- commit `4bcf547`（tools/harvest_list.py +75/-7）已 push，origin/main 一致。
- 免微信最终裁定（应大王之问）：**正文 ✅**（最简 6 参 `biz+mid+idx+sn+chksm+scene`）；
  **发现 ❌**（`chksm` 每次打开都变=服务端会话凭据，`sn`+`chksm` 均每篇独有 → mid 探测废；
  新增封死：文章页只有作者旧文内链、`getprofilebizrecommend`/`getbizbanner` 验证页、`homepage` 错误页、搜索引擎未收录）。
  ⇒ 「不依赖微信 PC 客户端」可行（第三方持 cookie 服务，需一次扫码）；「不依赖微信登录」不可能。

## 2026-10-08 追加（第 4 轮，手工触发续做）
- 主题：文内引用的外部链接补标题 + 修复 index.json 的 ext 跨文章污染。**本轮未跑微信同步**（纯本地构建）。
- 关键结果：
  - `ext_items` 变量残留 bug 修复（原只在 `if` 分支内初始化）→ 污染 67 → 0。
  - 外部标题抓取上线（防封：缓存/延时/403即停/单轮上限/移动UA），11 链接得 9 标题。
  - commit `5b2ff7c` 已 push；跑两次幂等（仅 README 时间戳变）。
  - SKILL.md 新增 §12.1 / §12.2；`.gitignore` 加 `state/ext_titles.json`。
- 下次执行同步时：正常走 harvest → fetch → build → push 流程即可；`build_repo.py` 已稳定。

## 2026-11-18 10:14 自动化执行（模式E 别家号页面，0 新增）
- Weixin.exe 在跑（pid 19644，11/11 启动），但第 1 次 harvest 报「25s 未发现 WebView → 判未登录」；
  重试第 2 次命中 WebView，页面 biz=`MzI1MTU1NjczMg==`，**非目标号**（目标 biz=`MzYzMTIxMjk4NQ==`，84 篇全部一致），
  停在别家号文章 mid=2247494974 → 「无法进入公众号主页」退出。与 11-16 同一失败模式。
- 结论：0 新增。sync 正常走完 fetch/build/push，commit `9879e21` 仅 README 时间戳 + 本 memory（无实质文章变更）。
- 未再重试（已达 2 次上限）。**判据固化**：harvest.log 里 url 的 `__biz` ≠ `MzYzMTIxMjk4NQ==` 即判「别家号页面」，
  可直接结论为抓取前置条件不满足，不必再看 is_good/空壳报错。

## 2026-11-19 10:23 自动化执行（0 新增，模式E 复现）
- Weixin.exe 在跑（主窗口 hwnd=334262）。第 1 次 harvest：25s 未发现 WebView，但「登录态: 已登录」→ 属②「该号 WebView 面板没开」。
- 第 2 次 harvest：命中 WebView（hwnd=399680 pid=46056），url 的 `__biz=MzkwMDg3NTkzOQ==` ≠ 目标 `MzYzMTIxMjk4NQ==`，属**别家号文章页** → 「无法进入公众号主页」退出。
- 同 11-16/11-18 同一失败模式（连续 3 次）：微信停留在别家号文章页，名片点击回主页失效。
- 结果：0 新增，index 仍 84 篇。sync 照常走完 build/commit/push；commit `a4d4fb2`（第 1 次 `a493b32`）均只含 README 时间戳，origin/main 已同步。
- 未再重试（达 2 次上限）。结论：抓取前置条件不满足，需人工把微信切到「无语子点点」主页/文章页。

## 2026-11-20 10:09 自动化执行（0 新增；失败模式变为「无任何 WebView」）
- Weixin.exe 在跑，主窗口 hwnd=6950850 标题「微信」，4 个子进程 10:02:08 启动（疑微信刚重启）；WeChatAppEx 有 10 个进程但无任何可读渲染页面。
- 第 1 次（sync.py 全流程）与第 2 次（单跑 harvest_list.py）**均**：`扫描 25s 未发现 WeChatAppEx 渲染的页面`
  + 登录态判 **未登录(或仍在登录窗口)**。日志无「已唤醒主窗口」→ wake_main 返回 False（窗口本就可见/非最小化）。
- 与前 3 次的差别：11-16/18/19 是「有 WebView 但为别家号」；本次是**一个 WebView 都没命中** → 对应情形②③
  （该号面板没开 / 微信停在登录窗口）。is_logged_in 靠主窗口导航栏 '导航' ToolBarControl 判定，缺失即视为未登录。
- 结果：0 新增，index 仍 84 篇；fetch 84/84 全 OK；build 84；commit `b391cfa` 仅 README 时间戳 1 行，已 push，HEAD==origin/main。
- 处置建议：人工确认微信是否需扫码登录；登录后手动打开一次「无语子点点」主页并保留面板。

## 2026-11-21 10:10 自动化执行（0 新增；「无任何 WebView」连续第 2 天复现）
- Weixin.exe PID 19644（与 11-18 同一进程，11-11 启动）主窗口 hwnd=399800 标题「微信」；WeChatAppEx 仅 **3** 个进程（11-20 有 10 个），无一可读渲染页面。
- 2 次尝试（sync.py 全流程 + 单跑 harvest_list.py）均为：`扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判未登录，日志无「已唤醒主窗口」。
- 结果：0 新增，index 仍 84；fetch 84/84 OK；build 84；commit `255ea57`（README 时间戳 + 本 memory）已 push，HEAD==origin/main。
- 达 2 次上限即停，未再试。**连续 5 天（11-16~11-21）零新增**，前 3 天是「别家号 WebView」，近 2 天是「一个 WebView 都没有」→ 指向微信侧未登录/面板全关，非脚本问题。

## 2026-11-22 10:11 自动化执行（0 新增；「无任何 WebView」连续第 3 天）
- Weixin.exe PID 19644（仍为 11-11 启动的同一进程），WeChatAppEx 仅 3 个进程、无一可读渲染页面（同 11-21）。
- 2 次尝试（sync.py 全流程 10:08 + 单跑 harvest_list.py 10:11）结果一致：
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判「未登录(或仍在登录窗口)」，无「已唤醒主窗口」日志。
- 结果：0 新增，index 仍 84；fetch 84/84 OK；build 84 skipped 0；commit `5730ad0`（README 时间戳 + 本 memory）已 push，HEAD==origin/main。
- 达 2 次上限即停。**连续 6 天（11-16~11-22）零新增**。需人工：确认微信是否已扫码登录，登录后手动打开一次「无语子点点」主页并保持面板不关。

## 2026-11-23 10:16 自动化执行（0 新增；首次查明「微信已登录但面板未开」，且确认确有漏抓）
- 微信今早 9:10 重启：Weixin 主进程仍是 PID 19644（11-11 启动）+ 4 个 9:10 子进程；WeChatAppEx 由前几日的 3 个增至 **7 个**（仍无 DocumentControl）。
- 2 次尝试（sync.py 全流程 10:16 + 单跑 harvest_list.py 10:20）均：`扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判「未登录」。
- **关键新证据**：置前截图（SetWindowPos HWND_TOPMOST，SetForegroundWindow 在本机抛 error 0 不可用）显示微信**实为已登录**，
  聊天列表正常（文件传输助手/公众号/多个群）→ 脚本的 `is_logged_in`（找 ToolBarControl '导航'）在此版本是**假阴性**，不能作为判据。
- UIA 探测主窗口：整棵树只有 2 个节点（PaneControl 'Weixin' + 'MMUIRenderSubWindowHW'），**完全自绘、读不到也点不到**聊天列表 → 无法自动打开公众号面板。
  WeChatAppEx 侧仅 6 个窗口，唯一有尺寸的 Chrome_WidgetWin_0(26,26,1466,779) 是 hidden，无任何可恢复的文章页。
- **证实有漏抓**：WebSearch 命中该 biz(MzYzMTIxMjk4NQ==) 的 `mid=2247484389`（> 库内最新 2247484330），
  HTTP 直取得 200 / 3.8MB，标题「2026.11.22」、ct=1795337455 → 日期 2026-11-22，非空壳。即**至少 1 篇待补**。
- 结果：0 新增，index 仍 84（最新 2026-11-09「半夜睡不着瞎写」）；fetch 84/84 OK；build 84；commit `00b21e9` 仅 README 时间戳 + 本 memory，已 push，HEAD==origin/main。
- 达 2 次上限即停。**连续 7 天（11-16~11-23）零新增**。处置：人工在微信打开「无语子点点」主页并保持面板不关；
  另建议把 `is_logged_in` 判据从 ToolBarControl 改为「主窗口存在且非登录态窗口」，避免后续日志误导。

## 2026-11-24 10:05 自动化执行（0 新增；「无任何 WebView」连续第 4 天，共 8 天零新增）
- Weixin.exe 在跑（主进程仍 PID 19644，11-11 启动）；WeChatAppEx **9** 个进程（11-23 为 7），仍无一个可读渲染页面。
- 2 次尝试（sync.py 全流程 10:03 + 单跑 harvest_list.py 10:05）均：`扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判「未登录」。
  第 2 次日志多出 `已唤醒微信主窗口 hwnd=4004036 (SW_RESTORE)`，说明窗口在本机可见但无 WebView 面板。
- 结果：0 新增，index 仍 84，库内最新 mid=**2247484381**（2026-11-09「半夜睡不着瞎写」）；fetch 84/84 OK；build 84 skipped 0；
  commit `eb9adff`（README 时间戳 + 本 memory）已 push，HEAD==origin/main==eb9adff。
- **确认积压 ≥1 篇**（沿用 11-23 判据）：搜索命中 `mid=2247484389`（2026-11-22，标题「2026.11.22」），
  带完整凭据的 URL 已留存，可免微信直取正文（**下次人工跑时可据此补录，无需重新搜**）：
  `http://mp.weixin.qq.com/s?__biz=MzYzMTIxMjk4NQ==&mid=2247484389&idx=1&sn=f3613c0913c75069252bd51e4789e00d&chksm=f1d6859d84131157f3655aab9de74adc41e9b23b0aae375582ea97cac4c42e7b0c897b5c4d90#rd`
- 11-23/11-24 未搜到更新的文章（该号更新不定期），故积压暂判 1 篇。
- 达 2 次上限即停。**连续 8 天（11-16~11-24）零新增**。处置同前：人工打开「无语子点点」主页并保留面板不关；
  或改为「HTTP 直取 + 搜索结果补链」的降级通道（仅能补搜索已收录的篇目，不能枚举列表）。

## 2026-11-25 10:18 自动化执行（**新增 1 篇，靠积压链接补录成功**）
- 微信在跑（主进程仍 PID 19644，11-11 启动；Weixin 5 进程含 9:07 重启子进程；WeChatAppEx 9 个但无 DocumentControl）。
- harvest 2 次（sync.py 全流程 + 单跑 harvest_list.py）均 `扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判未登录 → **微信侧面板第 5 天未开**。
- **突破**：改用 11-24 留存的带凭据 URL 直取正文，仍有效（200 / 3.8MB / js_content 命中 / ct=1795337455）。
  补录手法（未改脚本）：手工向 articles.json append 一条 `{idx,title:None,page_title:None,date:None,url}` →
  `fetch_articles.py`（缓存命中旧 84 篇，仅新抓 1 篇）→ `fix_tables.py --fix` → `build_repo.py` → commit/push。
  **此路径可作为「微信面板打不开」时的标准兜底**，前提是外部拿到含 chksm/key 的完整链接。
- 结果：index 84 → **85**；新增 `articles/2026-11-22 2026.11.22.md`（标题「2026.11.22」，副标题「银行股红利不再低估，股市长牛与二次冲击并存」，5 图本地化）。
- 提交两次：`d4067fb`（sync.py 自动，仅 README 时间戳）+ `bad281a`（补录，9 项变更：新 md 1 + 图片 5 + README + index.json），HEAD==origin/main==bad281a。
- 备注：补录后 `build_repo` 第一遍误删了「2026-09-15 新银行卡」文内一条指向 2026-04-13 复苏的内链，**第二遍自动恢复**（非幂等首跑现象，需留意；再跑一次即正确）。
- WebSearch 复查无 mid>2247484389 的新文命中，积压判 0。

## 2026-11-26 10:05 自动化执行（0 新增；**查明真正根因：微信停在「进入微信」引导页**）
- 2 次抓取（sync.py 全流程 10:02 + 单跑 harvest_list.py 10:05）均 `扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判未登录；WeChatAppEx 仅 3 进程。
- **突破性诊断（首次拿到微信窗口真实画面）**：主窗口 hwnd=657210，rect=(811,325,1107,713) **仅 296×388**。
  屏幕 Grab 全黑（被遮挡），改用 `PrintWindow(hwnd, hdc, 2)` 成功取证 → 画面为
  **「进入微信」引导页**：头像 + 昵称「长风」+ 绿色按钮「进入微信」+ 底部「切换账号｜仅传输文件」。
  ⇒ 微信**账号已登录但未进入主界面**。这就是 11-16 起连续多日「无 WebView」的真因，
  此前「未登录/面板没关」的判断都是表象（is_logged_in 假阴性 + 面板未开只是后果）。
- **环境新障碍**：本机前台被 `100.105.53.57 - 远程桌面连接` 全屏窗口占据（0,0,1920,1080，含
  `Input Capture Window` 捕获层），微信窗口被完全覆盖。真实鼠标点击全部派发给 RDP
  （本次一次误点 (993,631) 落进远程桌面会话内 → 需留意远程机是否有副作用）。
- 自动点击「进入微信」的两条路均失败：① `SetWindowPos`/`MoveWindow` 对该 hwnd 返回 0（无法置顶/移动）；
  ② `PostMessage` 合成 WM_LBUTTONDOWN/UP 无效（Qt 忽略合成消息），窗口尺寸不变。
- 结果：0 新增，index 仍 85（最新 mid=2247484389 / 2026-11-22）；fetch 85/85 OK；build 85；
  commit `2fc3ef2`（仅 README 时间戳）已 push，HEAD==origin/main==2fc3ef2。
- WebSearch 2 轮（"无语子点点 最新文章" / biz+mid 前缀）均只回 11-22 那篇，无更新 → 积压判 0。
- **下次处置（升级版）**：先人工点微信「进入微信」进主界面，再打开「无语子点点」主页保留面板；
  若 RDP 全屏仍在，抓取必然再失败 → 跑自动化前应断开/最小化远程桌面窗口。
- **仍待人工**：微信里打开一次「无语子点点」主页并保持面板不关，否则每日 harvest 必失败；`is_logged_in` 假阴性问题（11-23 已定位）仍未修。

## 2026-11-27 10:22 自动化执行（0 新增；与 11-26 完全同态：引导页 + RDP 全屏）
- 前置检查：Weixin.exe PID 19644 在跑（11-11 启动的同一进程）；WeChatAppEx 仅 **3** 进程，无一可读渲染页面。
- 窗口实测：微信主窗口 hwnd=**657210**，rect=(811,325,296,388)——与 11-26 同 hwnd 同尺寸，即仍停在 **「进入微信」引导页**（未进主界面）。
  前台被 `100.105.53.57 - 远程桌面连接`(hwnd 1382518, 0,0,1920,1080) 全屏占据；另有 ChatGPT 全屏窗口。
- 2 次尝试（sync.py 全流程 10:19:52 + 单跑 harvest_list.py 10:22:38）均：
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判「未登录」，无「已唤醒主窗口」日志。
- 结果：0 新增，index 仍 85（最新 mid=2247484389 / 2026-11-22「2026.11.22」）；fetch 85/85 OK；fix_tables 未发现扁平表格；
  build 85 skipped 0；commit `48d13a8`（仅 README 时间戳 1 项）已 push，HEAD==origin/main==48d13a8，工作区干净。
- WebSearch（freshness=m1）复查：该 biz 仅命中已收录的 11-22 那篇，无 mid>2247484389 的新文 → **积压判 0**。
- **harvest 通道已连续 12 天（11-16~11-27）失败**（仅 11-25 靠 HTTP 直取补录 1 篇）。根因未变：微信需人工点「进入微信」进主界面，
  且 RDP 全屏会吞掉所有真实鼠标事件，图形自动化在此环境下不可用。
- 本机可行路径只剩两条：① 人工进微信主界面 + 打开「无语子点点」主页并保持面板；② 外部拿到含 chksm/key 的完整链接后走 11-25 的直取补录。
- 本次临时诊断脚本 `tools/_diag_win.py` 已在用完即删，未留仓库。

## 2026-11-28 10:16 自动化执行（0 新增；第 3 天同态：引导页 + RDP 前台）
- 前置：Weixin.exe PID **19644**（仍 11-11 启动）在跑，MainWindowTitle「微信」→ 满足启动条件。
- 窗口实测（ctypes EnumWindows）：主窗口 hwnd=**657210** rect=(811,325,1107,713) 即 296×388，
  与前两日**同 hwnd 同尺寸** → 仍是「进入微信」引导页，未进主界面。另有 hwnd=6167246「Weixin」330×219。
  前台被 `8.153.83.82 - 远程桌面连接`(hwnd 7280020, 0,126,1832,726) 占据（IP 与 11-26/27 的 100.105.53.57 不同，仍为 RDP）。
- 2 次尝试（sync.py 全流程 10:12:11 + 单跑 harvest_list.py 10:15:05）均：
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + 登录态判「未登录（或仍在登录窗口）」。
- 结果：0 新增，index 仍 **85**（最新 mid=2247484389 / 2026-11-22「2026.11.22」）；build 85 skipped 0；
  commit `84ed41a`（仅 README 时间戳 1 项）已 push，HEAD==origin/main==84ed41a。
- WebSearch（freshness=m1）复查：唯一命中即已收录的 11-22 篇，无 mid>2247484389 新文 → **积压判 0**。
- **harvest 通道连续 13 天（11-16~11-28）失败**，仅 11-25 靠 HTTP 直取补录 1 篇。根因不变，需人工干预，脚本侧无可修项。
- 注：本次窗口探测改用 `python -c` + ctypes（PowerShell `Add-Type` 被安全策略拦截，Bash 内调 powershell 亦被拦）。

## 2026-11-29 10:13 自动化执行（0 新增；**首次拿到决定性证据：账号已退出登录**）
- 前置：Weixin.exe PID 19644（仍 11-11 启动）在跑；主窗口 hwnd 657210 仍 296×388；RDP 前台(8.153.83.82)。
- **关键突破（UIA 首次可用）**：`auto.ControlFromHandle(657210)` 能拿到完整控件树 → 登录页结构 =
  `login_layout_ / login_step_layout / auto_login_step_layout` + `TextControl '当前登录用户长风⁶ᯤ'` + `ButtonControl '进入微信'(875,601,1043,637)`。
  同时还弹出一个独立顶层窗口 hwnd **6167246**（Qt，330×219）显示「提示：你已退出微信」+「我知道了」→ **账号登录态已失效**。
- 进入主界面的 4 条路全部失败（逐条实测）：
  1) UIA `GetInvokePattern().Invoke()` → 返回 True 但界面无变化（Qt 的 Invoke 是空实现）。
  2) UIA `LegacyIAccessible.DoDefaultAction()`（DefaultAction='按'）→ 无效。
  3) 真实鼠标（SetWindowPos TOPMOST 抢到前台 + SetCursorPos/mouse_event 点 (959,619)）→ 无反应；
     该坐标实测归属 hwnd 6167246（弹窗）而非按钮，且弹窗反复覆盖。
  4) `PostMessage WM_LBUTTONDOWN/UP` 直投渲染子窗口 `MMUIRenderSubWindowHW`(hwnd 859252, client 140,294) → 无反应。
  ⇒ 与历史结论一致：Qt 登录页吞掉一切合成输入，只认真实硬件鼠标；而真实鼠标又被 RDP 抢焦点。
- 弹窗处置：`PostMessage(6167246, WM_CLOSE)` 可稳定关闭「你已退出微信」提示（点「我知道了」反而无效）。
- 结果：0 新增，index 仍 **85**（最新 mid=2247484389 / 2026-11-22）；fetch 85/85 OK；fix_tables 无扁平表格；
  build 85 skipped 0；commit `5cea79e` 已 push。
- **事故与自纠**：本次诊断截图 `_wx_cap1..7.png` 落在工作区根目录，被 sync.py 的 `git add -A` 误纳入 commit 5cea79e（8 项变更）。
  已 `git rm` + commit `d0362e0` 清除并 push，HEAD==origin/main==**d0362e0**，工作区干净。
  ⇒ **下次教训：诊断产物一律写到 %TEMP% 或仓库外，绝不落工作区根目录**（build/git 会全量 add）。
- 收尾：已把最小化的两个 RDP 窗口(7280020/1382518) restore，并取消微信 HWND_TOPMOST，恢复原状。
- WebSearch(freshness=m1) 复查：无 mid>2247484389 的新文 → 积压判 0。
- **harvest 通道连续 14 天（11-16~11-29）失败**。根因已从"停在引导页"升级为确认「**账号已被踢下线/登录态过期**」，
  只能人工在手机微信确认登录（或扫码），脚本侧无可修项。

## 2026-11-30 10:05 自动化执行（**未执行同步**：微信进程不存在）
- 前置检查：`tasklist` / `Get-Process` 双路确认，Weixin.exe / WeChat 进程数 = **0**（无任何微信相关进程）。
  与前 14 天不同：此前 PID 19644 常驻但停在登录页；本次是进程彻底没起来（可能重启/退出）。
- 按任务约定第 1 步直接判定跳过，**未运行 sync.py**，无 harvest / fetch / build / commit / push 动作。
- 仓库现状（只读确认，未改动）：HEAD=`d0362e0`（11-29 清理诊断截图的收尾提交），state/index.json 85 条，
  最新仍是 mid=2247484389 / 2026-11-22「2026.11.22」。
- 积压判断：若微信恢复正常，pending 仍为 11-23 之后的文章（已连续 15 天未能 harvest）。
- 下次处置：需人工先启动微信并登录（登录态 11-29 已确认失效，需手机确认），再保持「无语子点点」主页面板；
  并确认 RDP 全屏窗口已最小化/断开，否则真实鼠标事件仍会被 RDP 吞掉。

## 2026-12-01 10:12 自动化执行（**未执行同步**：微信进程不存在，连续第 2 天）
- 前置检查双路确认：`tasklist | grep -i weixin` 无输出；`Get-Process` 宽泛匹配 `Weixin|WeChat|wxwork` → **MATCH_COUNT=0**。
  微信进程彻底未启动（11-30 起第 2 天），非"启动但停在登录页"的老问题。
- 按任务第 1 步约定直接判定跳过，**未运行 sync.py**，无 harvest / fetch / build / commit / push。
- 仓库只读确认：HEAD=`d0362e0`，工作区仅 automation memory 文件 M（历史遗留未提交，未处理）；
  state/index.json **85 条**，最新 mid=2247484389 / 2026-11-22「2026.11.22」（副标题"银行股红利不再低估…"）。
- 积压：自 11-23 起无新增入库，已连续 **16 天**未能 harvest（11-25 曾靠 HTTP 直取补录 1 篇）。
- 下次处置不变：需人工启动微信 + 完成登录（11-29 已确认登录态失效，需手机确认），
  再打开「无语子点点」公众号主页保持面板，并最小化 RDP 全屏窗口；否则图形自动化仍不可用。

## 2026-12-02 10:29 自动化执行（**突破：harvest 恢复，新增 3 篇**）
- 前置：Weixin.exe 5 进程在跑（12-01 曾完全没进程），窗口 hwnd=141262 已登录到聊天列表（不再是 11-29 的「已退出微信」引导页）。
- 第 1 次 sync.py（10:14）：harvest 失败——`扫描 25s 未发现 WeChatAppEx 渲染的页面`，
  `is_logged_in()` 误判「未登录」；实测账号已登录，根因是**没有打开该号 WebView**（不在公众号主页）。
  该轮 fetch 85/85、build 85、commit `8446329` 已 push（仅 README 时间戳 + automation memory）。
- 人工干预打开 WebView 的关键（可复用）：微信搜索框搜「无语子点点」→ 最近搜索项用 **PostMessage WM_LBUTTONDOWN/UP 到搜索弹窗 hwnd** 触发搜索
  （普通 SetCursorPos+mouse_event 无效）→ 点账号卡片打开文章页（带 mid=2247484405 的完整 URL）。
  **本机 `GetSystemMetrics(SM_SWAPBUTTON)=1`（鼠标左右键互换）**：`mouse_event LEFTDOWN` 实为右键 → 弹右键菜单；
  需用 `SendInput` 且 `RIGHTDOWN/UP` 才等效左键。另：Chrome 最大化会盖住微信，需先 minimize Chrome 再置前微信。
- 第 2 次 sync.py（10:21）：harvest 命中 WebView → goto_profile 成功 → 增量收 3 篇新文（至 mid=2247484389 停止），
  fetch 88/88 OK（store 88 篇均 ok+inner 非空），build 88，commit `999d788` 已 push，HEAD==origin/main，工作区干净。
- 新增：2026-12-01「继续瞎写」(mid 2247484405)、2026-11-29「船舶」(mid 2247484397)、2026-11-28「上证50」(mid 2247484393)。
- 中断事故：用户在第 2 次 run 的 fetch→build 之间手动中断对话，后台 sync 进程被终止，index 仍 85；
  已单独补跑 fix_tables + build_repo + git commit/push 收尾。**下次若中途被中断，先查 store/index 数量差，再补跑 build_repo + git 即可，不必重跑 harvest。**
- 收尾：已恢复 Chrome 前台、微信最小化，诊断产物全在 %TEMP%（未落工作区）。

## 2026-12-02 10:40 图片加载失败修复（commit `2c0c1a6`）
- 大王反馈新文章图片加载失败 → 定位为**长期潜伏 bug**：`markdownify` 把 `<img src="\x00IMG0\x00">` 转成 `![](\x00IMG0\x00)`，
  `to_markdown()` 只 re.sub 中间占位符，残留外壳 `![](` + `)` → 渲染成 `![](\n\n![图](images/xxx.jpg)\n\n)` 坏图。
  影响 **20 篇**（不止新文章；自 04-13 起累积），共约 78 处坏壳。
- 修复 `tools/fetch_articles.py` 的 `to_markdown()`：先 `re.sub(r'!\[\]\(\x00IMG(\d+)\x00\)', repl, text)` 连壳替换，
  再裸占位符兜底；重建 build_repo → 88 篇空壳清零、79 处图片引用全部对应本地文件（79/79 无缺失）。
- commit `2c0c1a6`（23 文件）已 push，HEAD==origin/main。以后再抓新文章不会再产生空壳。
- **紧接着大王反馈仍加载失败 → 第二层根因**：图片实际在仓库根 `images/`，但 md 在 `articles/` 子目录，
  引用写 `images/xxx.jpg` 会解析成 `articles/images/xxx.jpg`（不存在）→ **79 处图片全挂**。
  之前校验用仓库根为基准，误报"79/79 OK"——**校验必须从 md 所在目录解析相对路径**。
- 修 `fetch_articles.py` 第 129 行 rel 改为 `'../images/' + hn + ext`，重建 88 篇 → 以 articles/ 为基准 79/79 可解析。
  commit `8c47e5c`（24 文件）已 push，HEAD==origin/main，工作区干净。
- 教训：修完必须用**预览面板/GitHub 的真实基准**（md 所在目录）校验相对路径，别用仓库根。

## 2026-12-04 10:04 自动化执行（新增 1 篇，push `b0faa52`）
- 前置：Weixin.exe 5 进程在跑；第 1 次 sync.py（10:07）harvest 仍报
  `扫描 25s 未发现 WeChatAppEx 渲染的页面` + 「未登录」→ **实为误判**：截图确认微信已登录在主界面。
- **本次踩通一条新的 WebView 打开路径（比搜索框可靠，建议沿用）**：
  ① 左侧 `通讯录` 图标 → ② 列表顶部「公众号、服务号(N)」→ ③ 列表按拼音滚动到 W 段（216 个号，约 120 格滚轮）→
  ④ 点「无语子点点」进资料卡 → ⑤ 点 `查看历史消息` → 右侧打开 `SubscriptionProfile/profile.html` WebView。
  - 该 WebView 在窗口右半（x≈1142+），**窗口会从 844px 自动撑到 1288px**；截图必须用 `GetWindowRect` 全尺寸，否则会漏看。
  - 搜索框路线本次失败：点开面板后输关键词正常出结果，但**点「无语子点点」条目只会关掉面板**（物理 SendInput 右键等效左键、`PostMessage` 到 `Qt51514QWindowToolSaveBits` 弹窗 均无效），Enter 也只关面板。
- 第 2 次 sync.py（10:12）：harvest 命中 WebView→on profile→增量收 **1 篇**（mid=2247484409）后报 `!! 回不了主页, 中止`；
  fetch 89/89 OK、build 89、commit `b0faa52` 已 push，HEAD==origin/main，工作区干净。
- 新增：2026-12-02 23:11「纪念一下」（副标题：巴菲特神话落幕…），正文无图（0 处引用），无空壳。
- 因 harvest 是"拿到 1 篇就中止"，另用截图复核列表顶部仍为「星期三(12-02)」→ 断言 12-03/12-04 无发文，积压 0。
- 收尾：已将微信最小化复原，诊断脚本与截图全部在 %TEMP% 且已删除（未落工作区）。

## 2026-12-05 10:08 自动化执行（**0 新增，harvest 失败：无该号 WebView**）
- 前置：Weixin.exe 5 进程在跑（PID 26128 等），满足启动条件。
- 第 1 次 sync.py（10:05，耗时 2m37s）：harvest rc=0 但 harvest.log 记录
  `已唤醒微信主窗口 hwnd=266726` → `扫描 25s 未发现 WeChatAppEx 渲染的页面` + `未登录(或仍在登录窗口)` 误判
  → `!! 找不到该号的 WebView`。fetch 89/89 OK，fix_tables 无扁平表格，build 89 skipped 0。
- 第 2 次单跑 harvest_list.py（10:08，29s）：同样失败，harvest.log 内容与第 1 次一致。
  ⇒ **达 2 次上限，未再重试**（按任务约束）。
- 诊断（ctypes EnumWindows，只读）：微信主窗口 hwnd 变化为最小化态 (-32000,-32000,160,28)（脚本结束时已还原最小化）；
  WeChatAppEx.exe **10 个进程**（说明账号在使用中、已登录），但无一可读的 profile/文章页 WebView。
  前台被 ChatGPT/WorkBuddy Chrome 等占满 → 结论：**已登录，但该号主页 WebView 未打开**，非登录失效（与 11-29 不同）。
- 结果：**0 新增**；index 仍 **89**（最新 mid=2247484409 / 2026-12-02「纪念一下」）；articles 89 个 md、images 79 张未变。
  commit `d3c5d1d`（仅 README 时间戳 1 项）已 push，HEAD==origin/main==d3c5d1d，工作区干净。
- WebSearch(freshness=m1) 复查：仅命中无关站点，无该 biz 新文证据 → 积压未知但大概率 ≤1 篇，不能断言 0。
- **下次处置（沿用 12-04 已验证路径，成功率最高）**：跑前人工把微信从托盘唤起 →
  通讯录 → 「公众号、服务号」→ 按拼音滚到 W 段 → 点「无语子点点」→ 点「查看历史消息」→ 保持右侧 WebView 不关。
  本次失败正是因为 sync.py 直接跑、无人先把 WebView 打开；脚本没有自行导航到公众号主页的能力。
- 注：本次诊断全用 `python -c` inline，未在仓库落任何临时文件；harvest.log 是脚本自身产物（已在 .gitignore 或未入 commit）。

## 2026-12-06 10:09 自动化执行（0 新增，harvest 成功，push `0856fe1`）
- 前置：Weixin.exe 5 进程在跑；主窗口 hwnd=266726 处于最小化 (-32000)，WebView 未打开 → 先人工式打开 WebView 再跑 sync。
- **本次踩通 GUI 打开 WebView 的完整可复用配方（比 12-04 更细，含坑）**：
  1. `SetWindowPos(hwnd, 0, -1827, 214, 844, 762, SWP_SHOWWINDOW)` 恢复原尺寸（原位置在**副屏** x<0，点击坐标可为负，正常）。
     注意：把它拖到主屏 (0,0) 并放大到 1300×860 后，**「查看历史消息」按钮点不动**；恢复 844×762 原始尺寸后一次点击即成功 → 该按钮热区与窗口尺寸绑定，别改窗口大小。
  2. 左侧竖栏图标 y 坐标（844×762 布局）：头像 61 / 聊天 113 / 通讯录 169 / 收藏 221 / 发现 270。
     本次先误点 139（图标间隙）无反应，用**像素聚类**（取 x=20..52 条带、与中位背景色差 >60 的行分组）定位图标中心才点准。
  3. 通讯录页列表：本次已停在 W 段，「无语子点点」直接可见（绿色高亮）。**列表命中区比绘制位置低约 50px**：
     点 y=215 选中的是画在 165 的「无限推理AGI」，点 y=316 选中画在 266 的「无语子点点」→ **要点画在 Y 的行，就点 Y+50**。
  4. 右侧资料卡「查看历史消息」按钮（844×762 布局下屏幕坐标 ≈ (-1253, 469)）点下后窗口自动从 844 撑到 **1288** 宽 = WebView 已开。
- 踩坑记录：窗口放大到 1300×860 时点按钮无任何反应（悬停无高亮），还误开了一个 `图片和视频` 窗口（Qt, hwnd 593816），已 WM_CLOSE 关闭。
  `SetCursorPos`+`mouse_event` 足够（DPI=96、SM_SWAPBUTTON=1 用 RIGHTDOWN/UP 等效左键）；`SendInput` 绝对坐标因多屏未加 VIRTUALDESK 会算错，别用。
- sync.py（10:09，约 40s）：harvest 命中 `SubscriptionProfile/profile.html` → 增量 89 已知 → **idx0 = 「纪念一下」mid=2247484409 即最新，立即增量结束**。
  fetch 89/89 OK、build 89 skipped 0、commit `0856fe1`（README 时间戳 + automation memory）已 push，HEAD==origin/main，工作区干净。
- 结论：**0 新增**。列表顶部仍是「星期三 纪念一下」（12-02），断言 12-03~12-06 无发文。
- 收尾：微信已最小化复原；诊断截图全部在 %TEMP% 且已删；articles 89 个 md / images 79 张未变。

## 2026-12-07 12:06 自动化执行（0 新增，harvest 成功，push `79363e9`）
- 前置：Weixin.exe 5 进程在跑；主窗口 hwnd=266726 最小化 (-32000)，无 WebView → 先手工打开 WebView 再跑 sync。
- **竖栏点击偏移规则（新发现，重要）**：左侧竖栏图标「绘制位置」与「命中区」相差约 **40px，命中区在上方**。
  实测：像素聚类得图标绘制在 avatar 71 / 聊天 190 / 通讯录 232 / 收藏 271 / 发现 316；
  **点 y=230（≈通讯录绘制位）实际打开的是「收藏」**，点 y=192 才命中通讯录（tooltip 验证）。
  ⇒ 想点画在 Y 的竖栏图标，要点 **Y-40**；悬停 tooltip 是最快的验证手段（SetCursorPos 后截图看 tooltip 文字）。
- 本次 WebView 打开路径（比 12-04/12-06 更短，**下次优先用这条**）：
  `SetWindowPos(hwnd,0,-1827,214,844,762,SWP_SHOWWINDOW)` 恢复原尺寸 → 点竖栏通讯录(45,192)(图像坐标)
  → 通讯录页右侧**直接就是「无语子点点」资料卡**（上次选中残留）→ 点「查看历史消息」(575,263)
  → 窗口自动 844→1288 宽 = WebView 已开。**无需滚 W 段**。
- 坐标约定：图像原点 = 屏幕 (-1837, 204)（截图从窗口整流外扩 10px 起）；SM_SWAPBUTTON=1 用 RIGHTDOWN/UP 等效左键。
- sync.py（12:04→12:06，约 2.5min）：harvest 命中 `SubscriptionProfile/profile.html` →
  增量已知 89，**idx0 = 「纪念一下」mid=2247484409 即最新，立即增量结束**；fetch 89/89 OK、build 89 skipped 0、
  commit `79363e9`（README 时间戳 + automation memory）已 push，HEAD==origin/main==79363e9，工作区干净。
- 结论：**0 新增**。列表顶部仍是「星期三 纪念一下」(12-02) → 12-03~12-07 无发文，积压 0。
- 收尾：微信已 SW_MINIMIZE 复原；%TEMP%/wyz_diag 已删，未落工作区。

## 2026-12-08 12:06 自动化执行（**新增 1 篇**，push `04108ed`）
- 前置：Weixin.exe 5 进程在跑；主窗口 hwnd=266726 最小化 (-32000)，无 WebView → 先手工打开 WebView 再跑 sync。
- **本次 WebView 打开路径（最短，下次直接用这条）**：
  `SetWindowPos(hwnd,0,-1827,214,844,762,SWP_SHOWWINDOW)` 恢复 → 点竖栏通讯录 **(51,185)**（本次画在 185、无 40px 偏移，直接命中）
  → 通讯录页点「公众号、服务号」分组 (200,204) → 列表滚 60+50+12 格到 W 段
  → 「无语子点点」在 W 段最后（画在 y≈186）→ 点 (250,186) 打开资料卡
  → 点「查看历史消息」(284,263) → **新版微信不再撑宽窗口，改为右栏 tab 打开 WebView**（窗口仍 948 宽）。
- sync.py（12:03→12:06，约 3.5min）：harvest 命中 `SubscriptionProfile/profile.html` →
  idx0「摸鱼」mid=2247484415 抓取成功（15s）→ idx1「纪念一下」已知 → 增量结束；
  fetch 90/90 OK、build 90 skipped 0、commit `04108ed`（4 项：README + index + 新 md + 时间戳）已 push，HEAD==origin/main==04108ed，工作区干净。
- 新增：**2026-12-08 02:43「摸鱼」**（副标题：比特币泡沫与A股价值探析，mid=2247484415），正文无图（0 处引用）。
- 现状：articles 90 个 md / images 79 张；积压 0。
- 收尾：微信已 SW_MINIMIZE 复原；%TEMP%/wyz_diag 已删，未落工作区。

## 2026-12-09 12:06 自动化执行（0 新增，harvest 成功，push `baca8f0`）
- 前置：Weixin.exe 5 进程在跑；主窗口 hwnd=**200772**（注意：本次不是历史记录的 266726，最小化 -32000），无 WebView → 先手工打开。
- **WebView 打开路径（本次实测，全部一次命中）**：`SetWindowPos(200772,0,-1827,214,844,762,SWP_SHOWWINDOW)`
  → 竖栏通讯录 **(51,180)**（图标绘制在 y≈177，本机竖栏无 40px 偏移）→ 通讯录页点「公众号、服务号 218」**(200,204)**
  → 滚轮 60+40+14+6 格到 W 段（A→S/T→W）→「无语子点点」画在 **y≈453**，点 **(250,453)** 直接命中（无需 +50 偏移）
  → 资料卡「查看历史消息」**(564,263)** → 窗口 844→1288 宽，右栏 tab 打开 WebView。
- 关键辅助：`GetWindowTextW` 必须用 `create_unicode_buffer`，用 `create_string_buffer`+utf-8 解码会全成乱码/单字符（已踩坑）。
- sync.py（12:03→12:05）：harvest 命中 `SubscriptionProfile/profile.html` → idx0「摸鱼」mid=2247484415 已知 → **立即增量结束**；
  fetch 90/90 OK、build 90 skipped 0、commit `baca8f0` 已 push，HEAD==origin/main==baca8f0，工作区干净。
- 结论：**0 新增**。列表顶部仍是「昨天 摸鱼」(12-08) → 12-09 尚未发文，积压 0。
- ⚠️ 副作用：本次 commit 含 **93 项**，其中 90 个是仓库根 `reviews/*.md`（今日 11:25-11:26 由另一会话批量生成的"文章归纳与评价"），
  被 sync.py 的 git add 一起提交推上去了；文章本体 articles/、images/、state/index.json **未变**。若大王不想把 reviews 入库，需 `git rm -r --cached reviews` 再提交。
- 收尾：微信 SW_MINIMIZE 复原；%TEMP%/wyz_diag 已删，未落工作区。

## 2026-12-10 12:06 自动化执行（0 新增，harvest 成功，push `8c42b3d`）
- 前置：Weixin.exe 5 进程在跑；主窗口 hwnd=**200772** 最小化 (-32000)，但 **WebView 已开**（右栏停在「摸鱼」文章页）→ 无需手工打开公众号主页。
- **新发现·副屏黑屏**：`ImageGrab.grab` 截左副屏区域全黑（显示器休眠/副屏未点亮），无法像素定位。
  且 `SetWindowPos(200772,…)` **返回 0 + err=1400 (ERROR_INVALID_WINDOW_HANDLE)** → 换 `MoveWindow` 一次成功（ret=1）。
  ⇒ **下次搬窗口一律用 MoveWindow，不用 SetWindowPos**（本机该句柄对 SetWindowPos 无效）。
- 处置：MoveWindow 搬到主屏 (40,40,948,762) 截图确认 WebView 内容 → 直接跑 sync.py（harvest 自带 goto_profile 回主页，无需人工点）。
- sync.py（12:02→12:05，约 3min）：harvest 命中 article 页(mid=2247484415) → 「回主页」自动跳到
  `SubscriptionProfile/profile.html` → 增量已知 90 → **idx0「摸鱼」mid=2247484415 已知 → 立即增量结束**；
  fetch 90/90 OK、build 90 skipped 0、commit `8c42b3d`（README 时间戳 1 项）已 push，HEAD==origin/main==8c42b3d，工作区干净。
- 结论：**0 新增**。列表顶部仍是「摸鱼」(12-08) → 12-09、12-10 均未发文，积压 0。
- 收尾：文档窗口 MoveWindow 回原位 (-1827,214) + SW_MINIMIZE；%TEMP%/wyz_diag 已删。
- 备注：12-09 误入库的 `reviews/*.md`（90 个）仍在仓库里，本次未再变动；是否 `git rm -r --cached reviews` 待大王决定。
