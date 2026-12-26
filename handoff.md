# Handoff｜手帳風互動簡報模板與三下國語寫作庫

## ⏯️ 目前做到哪
- 已完成 **L1＋L2 專案初始化**（建立 `AGENTS.md`、`.gitignore` 與 GitHub 公開庫 `linjingsiou-byte/nani-3b-writing-decks`）。
- 已完成 **115 下三下南一版國語寫作引導（單元 1～4）互動簡報** 與 **授課總頁面選單（`index.html`）**：
  - 雙聲台灣國語 MP3 音檔（`audio/u1/`～`audio/u4/`，共 134 個參照路徑 100% 齊備，無任何 API 金鑰外洩風險）。
  - 已修正單元 2 與單元 4 燈箱 SVG 圖解文字邊界，通過全站 Playwright 桌機／手機／字級（≥16px）實測。
- 已部署至 GitHub Pages，並同步登錄作品卡片至個人教學網站 `my-teaching-site`。

## 🚦 目前狀態
- **線上與離線皆可使用**：
  - 公開網站首頁：`https://linjingsiou-byte.github.io/nani-3b-writing-decks/`
  - 個人教學網站：`https://linjingsiou-byte.github.io/my-teaching-site/`
  - 本機亦可直接雙擊 `index.html` 離線播放。

## ➡️ 下一步
1. 課堂實際投影試教後，若有學生常問問題或想微調的引導語，再針對該單元更新版次（`_v2.html`）並 `git push`。
2. 若想將單元 2～4 剩餘部分神經語音片段也一併替換為 Gemini 3.8 Flash TTS，可執行 `python tools/upgrade_remaining_gemini_tts.py`。

## ⚠️ 注意事項
- 修改或套版製作新簡報時，務必保留 `scrapbook-deck-template_v1.html` 原範本不覆蓋。
- 本專案為公開 GitHub Pages repo，嚴禁將 `.gemini_api_key` 或學生個資放入專案目錄。
- 本次環境未掛載 Obsidian MCP 工具，L3 筆記未啟用。

## 🕐 最後更新
- **時間**：2026-12-26 21:15
- **更新者**：Antigravity @ LAPTOP-C73KGKMS
- **Git push 狀態**：✅ 已推至 `linjingsiou-byte/nani-3b-writing-decks`（main）
