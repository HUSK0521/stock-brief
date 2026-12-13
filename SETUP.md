# 安裝與部署

本機跑一次:

```bash
pip install -r requirements.txt
python build_site.py
```

## 你要做的設定(一次就好)

### 1. 建 GitHub repo 並推上去

先在 GitHub 網頁上建一個新的 repo(**不要**勾 Add README),然後:

```bash
git remote add origin https://github.com/你的帳號/stock-brief.git
git branch -M main
git push -u origin main
```

### 2. 開啟 GitHub Pages

Repo → **Settings** → **Pages** →
Source 選 **Deploy from a branch**,Branch 選 **main**,資料夾選 **/docs** → Save。

一兩分鐘後網址會是:

```
https://你的帳號.github.io/stock-brief/            ← TradeLab
https://你的帳號.github.io/stock-brief/brief.html  ← 早報
```

### 3. 允許 Actions 寫回 repo

Repo → **Settings** → **Actions** → **General** → 最下面
**Workflow permissions** 選 **Read and write permissions** → Save。

沒設這個的話,每日自動更新會在推送那一步失敗。

### 4.(選用)自訂網域

買好網域後,Settings → Pages → Custom domain 填進去,
再到網域商那邊把 DNS 指向 GitHub Pages。**要放廣告的話這步是必要的**——
AdSense 需要你自己擁有的網域。

---

## 之後怎麼運作

設定完就不用管了:

- 每個交易日台北時間 **17:00**(收盤與三大法人資料都已公布)自動執行
- 抓當天資料 → 重算全市場訊號 → 更新 `docs/index.html`（TradeLab）與 `docs/brief.html`（早報） → 自動提交
- GitHub Pages 偵測到變更會自動重新部署
- **不需要你的電腦開著,不需要 Claude**

想手動跑一次:Repo → Actions → 「每日產生早報」 → Run workflow。
