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

## 双域名 · 国内免翻墙版（12/07 起）

ave.ai 主域名国内被墙（studio.ave.ai 中转、上游接口也是公司域名，国内都连不上），所以同一份页面发两个地址：

| | 海外版 | 国内版 |
|---|---|---|
| 地址 | https://referral-race01.ave.ai/ | https://oft.aveai.trade/ |
| 仓库 | pc-h5-allpages/oft（本仓库，源码） | alexmarketing001/oft-s2-cn（只放生成好的页面，别直接改） |
| 榜单数据 | 浏览器每 30 秒请求 studio.ave.ai/oft2-board 中转 | 读同站静态文件 /data/board.json、/data/me.json，约每 10 分钟更新 |

国内版数据链路：studio 定时器 `ave-race-oft2-cn.timer`（每 10 分钟）→ `/opt/ave-race/oft2_cn_publish.py` 读本机中转结果 + 上游全量明细 →
写 `data/board.json`（榜单，地址已打码）和 `data/me.json`（「我的交易量」查找表，键是小写地址的 sha256 前 20 位，不含完整地址）→
用仓库专用部署密钥推到 oft-s2-cn → GitHub Pages 重新发布。脚本 12/18 18:00 后自动停发。

页面怎么区分：`body.src.html` 里 `STATIC_DATA` 只在域名是 aveai.trade 时为真，此时改读 /data/ 下的文件、状态显示「约每 10 分钟」、更新时间用数据本身的时间；海外版行为不变。

上线流程：本仓库改完 → `python3 build_page.py` → 推送本仓库（海外版）→ `./deploy_cn.sh`（生成国内版、推到 oft-s2-cn，被 studio 的数据提交挡住会自动合并重推）。
回归测试 S1–S5 覆盖国内版。

