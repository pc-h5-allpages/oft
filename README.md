# Ave × $OFT 社区交易狂欢赛 第二季 活动页

版式参照 ryde4.ave.ai（Four.meme 活动页），基础样式来自 OFT 第一季页面；方案以 Lark「Ave × $OFT 交易狂欢赛第二季 · 合作方案」为准。

## 文件
- `index.html`：发布用页面（样式、脚本、图片全部内嵌）。**不要直接改**，改下面的源文件后重新生成。
- `body.src.html`：正文和脚本。顶部「活动配置」有 `START_AT`（开赛时间，留空显示"上线时间待定"）和 `LEADERBOARD_API_URL`（榜单接口，留空显示"开赛后公布"）。
- `extra.css`：本活动样式（OFT 青绿＋紫色）。
- `build_page.py`：`python3 build_page.py` 生成 `index.html`，并校验排行榜奖励合计 40,000、共 300 名。
- `assets/`：Ave、OFT Logo；首屏主视觉 `hero-wide.jpg`（电脑，3200×1000：海报右半部分模糊铺底＋猫头币居右，CSS 居中铺满）/ `hero-tall.jpg`（手机），素材取自第一季海报。

## 活动口径
- 奖池 50,000 U（OFT 共出 60,000 U，另 10,000 U 投放 KOL，不在页面展示）：活动一 交易量排行榜 40,000 U（前 300 名，上榜门槛 500 U；1 万 / 8 千 / 5 千，4–10 名 500，11–30 名 300，31–100 名 50，101–300 名 20）；活动二 交易瓜分池：交易额（买入＋卖出）≥200 U 平分 10,000 U。
- 交易范围：Anubis Chain 官方 $OFT `0x90ba17416946622b37a833580aaebb2512558858`，交易按钮 https://ave.ai/token/0x90ba17416946622b37a833580aaebb2512558858-anubis
- 赛期 10 天：2026.12.05 18:00 — 12.15 18:00（UTC+8）。

## 预览与发布
- 预览：`python3 -m http.server 4182` → http://localhost:4182/
- 发布：本仓库 pc-h5-allpages/oft，GitHub Pages `main` 根目录，域名 https://referral-race01.ave.ai/（`CNAME`）。推送后 1–2 分钟生效，线上用 `?v=任意值` 绕开缓存。提交不加 Claude 署名。
- 第一季页面已归档：标签 `archive-oft-202611`（`git checkout archive-oft-202611` 可取回）。

## 待办
- 后端公开榜单接口（地址打码，字段同第一季）。活动二按交易额判定，和排行榜同一口径，接口字段同第一季即可。
- 结算用完整数据不得放进页面或仓库。
