"""生成 index.html（中文）和 en/index.html（英文）：样式沿用 OFT 交易赛模板，正文来自 body.src.html，Logo 全部 base64 内嵌。
英文版按 i18n_en.py 的对照表逐条替换中文生成；对照表有一条对不上、或替换完还剩中文，构建直接失败。
语言：顶栏「EN / 中文」切换并记住选择；没选过时按浏览器语言自动进对应版本；?lang=en / ?lang=zh 可强制指定。
用法：python3 build_page.py
"""
import base64
import os
import urllib.parse
import pathlib
import re

import i18n_en

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE / 'template-oft.html'  # OFT 交易赛页面原件（已归档到 _archive/oft-race-202611/页面）

CONTRACT = '0x90ba17416946622b37a833580aaebb2512558858'
CHAIN = 'anubis'
TRADE_URL = f'https://ave.ai/token/{CONTRACT}-{CHAIN}'
# 在 Ave App 内打开时改走 App 原生路由，直接进 $OFT K 线/交易页。
# 依据技术文档「Ave 路由（1.0.2开始支持）」：App 内用简写路由 native://m.ave.ai/kline/index?token=&chain=&symbol=（安卓 3.0.0 起与 iOS 对齐，
# 旧的 ave://openapp/kline 不再推荐）。https://tsgrysq47oqo.sg.larksuite.com/wiki/ROJSwaDzTiCmYUkr5KPlqqEogUg
TRADE_DEEPLINK = f'native://m.ave.ai/kline/index?token={CONTRACT}&chain={CHAIN}&symbol=OFT'
# 没有桥时用「Ave 路由」文档的完整路由 ave://open/v1?...&url=<urlencode 的 native 路由>（12/05 Alex 真机实测 T2 能打开；ave://link.ave.ai/kline 不行）
TRADE_APP_LINK = 'ave://open/v1?checkLogin=&miniVersion=&url=' + urllib.parse.quote(TRADE_DEEPLINK, safe='')
# 安卓用安卓自己的路由文档（「Ave url、H5跳转app页面对照表」打开k线页）：技术 12/05 补充——双端 2.4.0 才统一路由，
# 统一路由只覆盖新版；K 线这类老功能要用各端自己的路由，老版本安卓也能跳
TRADE_ANDROID_LINK = f'ave://openapp/kline?token={CONTRACT}&chain={CHAIN}'
COMMUNITY_GROUP_ID = '@TGS#_96668536'
# 跨链引导（12/06 Freya：九成用户得先把钱跨到 Anubis Chain）。「Ave 路由」文档「交易-跨链」native://m.ave.ai/trade/index?tradeType=bridge（iOS 1.1.0 起）；
# 安卓老路由文档没有跨链入口，安卓 3.0.0 起与 iOS 路由对齐，所以双端都走完整路由 ave://open/v1。App 外打开网页版 ave.ai/bridge。
BRIDGE_URL = 'https://ave.ai/bridge'
BRIDGE_DEEPLINK = 'native://m.ave.ai/trade/index?tradeType=bridge'
BRIDGE_APP_LINK = 'ave://open/v1?checkLogin=&miniVersion=&url=' + urllib.parse.quote(BRIDGE_DEEPLINK, safe='')
# (该档最后一名, 单人奖励)
TIERS = [(1, 6000), (2, 4000), (3, 3000), (10, 500), (30, 300), (100, 50), (300, 20)]
PUBLIC = 50  # 接口返回前的占位行数
# $OFT 官方 Ave 社群入群卡片（Ave App 生成的分享图，成员数那一行已抹掉）；文件不在就显示「开赛前公布」
COMMUNITY_NAME = 'Anubis🐱欧皇OFT'
# 入群卡片：Ave App 社群分享卡 + 底部「Ave 手机 App 钱包页面扫码加入」提示（oft-s2/promo/make_community_card.py 生成；12/05 领导要求，防止当成微信扫码）
COMMUNITY_CARD = HERE / 'assets' / 'community-card-scan.jpg'
COMMUNITY_CARD_EN = HERE / 'assets' / 'community-card-scan-en.jpg'
# 12/17 结算结果（oft-s2/settlement/build_settlement.py 生成，只含打码地址）；文件在就内嵌，页面改显示最终获奖名单
SETTLEMENT = HERE / 'assets' / 'settlement.json'


def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()


def color(rank):
    return 1 if rank <= 10 else 2 if rank <= 100 else 3


def reward(rank):
    return next(r for last, r in TIERS if rank <= last)


def label(first, last):
    return f'Top {first}' if first == last else f'{first}–{last}'


def community_join():
    if not COMMUNITY_CARD.exists():
        return '<p class="join-pending">$OFT 官方 Ave 社群入口将于开赛前在此公布。</p>'
    return ('<div class="join">'
            f'<img class="join-card" id="community-card" src="{data_uri(COMMUNITY_CARD, "image/jpeg")}" width="600" height="910" '
            f'alt="$OFT 官方 Ave 社群「{COMMUNITY_NAME}」入群二维码">'
            f'<div class="join-text"><p class="join-title">加入 $OFT 官方 Ave 社群「{COMMUNITY_NAME}」</p>'
            '<p class="join-app" id="join-app" hidden><a class="btn btn-cta" id="join-in-app" href="#">打开 Ave App 一键入群 <span aria-hidden="true">↗</span></a><span class="join-or">打不开的话，按下面步骤扫码入群：</span></p>'
            '<ol class="join-steps"><li>把入群图片保存到相册（手机上长按图片，或点下方按钮）</li>'
            '<li>打开 <b>Ave 手机 App 钱包页</b>，点「扫一扫」识别相册里的图片入群（微信、手机相机扫码无法加入）</li>'
            '<li>活动期间交易 $OFT 满 20 U，收官时仍在群内即可参与平分</li></ol>'
            '<button type="button" class="copy-button" id="save-community"><span>保存入群图片</span></button>'
            '</div></div>')


starts = {last + 1 for last, _ in TIERS[:-1]}

prize_rows, prev, check = [], 0, 0
for last, amt in TIERS:
    first, n = prev + 1, last - prev
    check += n * amt
    prize_rows.append(
        f'<tr class="t{color(first)}"><th scope="row"><span class="tier-name"><span>{label(first, last)}</span></span></th>'
        f'<td>{amt:,}<span class="unit">U</span></td><td>{n}</td><td>{n * amt:,}<span class="unit">U</span></td></tr>')
    prev = last
assert check == 30000 and prev == 300, (check, prev)

board_rows = ''.join(
    f'<tr class="tier{color(r)}{" tier-start" if r in starts else ""}"><th scope="row" class="rank-cell">{r:02d}</th>'
    f'<td><span class="wallet-pending">待更新</span></td><td class="numeric">—</td>'
    f'<td class="numeric reward-cell">{reward(r):,} U</td></tr>'
    for r in range(1, PUBLIC + 1))
board_rows += (f'<tr class="rest-row tier-start"><td colspan="4">第 {PUBLIC + 1}–300 名奖励见奖励分配表，'
               f'榜单仅公示前 {PUBLIC} 名，最终名次以活动结束后的审核结果为准。</td></tr>')

# 12/07 ave.ai 国内被墙，双域名同时启用：本仓库 referral-race01.ave.ai（海外，pc-h5-allpages/oft），
# 国内版 oft.aveai.trade（alexmarketing001/oft-s2-cn，deploy_cn.sh 用 OFT_SITE / OFT_OUT 生成到那个仓库）。页面内容两边一样，只有分享卡片地址不同。
SITE = os.environ.get('OFT_SITE', 'https://referral-race01.ave.ai/')
OUT_DIR = pathlib.Path(os.environ['OFT_OUT']).resolve() if os.environ.get('OFT_OUT') else HERE
tpl = TEMPLATE.read_text()
ave_logo = re.search(r'class="ave-logo" src="(data:[^"]+)"', tpl).group(1)
head = tpl[:tpl.index("</style>")].replace("content=\"#13294b\"", "content=\"#070b3a\"")
head = re.sub(r'<title>.*?</title>', '<title>Ave × $OFT 交易狂欢赛 第二季｜50,000 USDT 奖池</title>', head)
head = re.sub(r'<meta name="description"[^>]*>',
              '<meta name="description" content="在 Ave.ai 交易 Anubis Chain 官方 $OFT：交易量排行榜前 300 名按名次分 30,000 USDT，冠军 6,000 USDT；交易满 200U 瓜分 10,000 USDT；加入官方社群并交易满 20U 再分 10,000 USDT。活动时间 2026.12.05 18:00 — 12.15 18:00（UTC+8）。">', head)
head = re.sub(r'<meta property="og:title"[^>]*>', '<meta property="og:title" content="Ave × $OFT 交易狂欢赛 第二季">', head)
head = re.sub(r'<meta property="og:description"[^>]*>',
              '<meta property="og:description" content="50,000 USDT 奖池！交易量排行榜前 300 名按名次分 30,000 USDT，冠军独得 6,000 USDT；交易满 200U 瓜分 10,000 USDT；加入官方社群交易满 20U 再分 10,000 USDT。">', head)
ALTERNATES = (f'  <link rel="alternate" hreflang="zh-CN" href="{SITE}">\n  <link rel="alternate" hreflang="en" href="{SITE}en/">\n'
              f'  <link rel="alternate" hreflang="x-default" href="{SITE}">\n')


def social_meta(url, image, title, desc, alt):
    """分享预览：og:url / og:image（Line 出的 1200×600 图，中英各一张，12/04）+ X 大图卡片。"""
    return (f'  <meta property="og:url" content="{url}">\n'
            f'  <meta property="og:image" content="{SITE}{image}">\n'
            '  <meta property="og:image:type" content="image/png">\n'
            '  <meta property="og:image:width" content="1200">\n  <meta property="og:image:height" content="600">\n'
            f'  <meta property="og:image:alt" content="{alt}">\n'
            '  <meta name="twitter:card" content="summary_large_image">\n'
            f'  <meta name="twitter:title" content="{title}">\n  <meta name="twitter:description" content="{desc}">\n'
            f'  <meta name="twitter:image" content="{SITE}{image}">\n')


def lang_script(here, there, there_url):
    """没手动选过语言时按浏览器语言跳转；?lang= 可强制指定并记住。爬虫不跑脚本，分享预览不受影响。"""
    return ("  <script>(function(){try{var k='oft2-lang',q=new URLSearchParams(location.search).get('lang'),p;"
            "if(q){p=/^zh/i.test(q)?'zh':'en';localStorage.setItem(k,p);}else{p=localStorage.getItem(k);}"
            "if(!p){var ls=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||''];"
            "p=ls.some(function(l){return /^zh/i.test(l)})?'zh':'en';}"
            f"if(p==='{there}')location.replace('{there_url}'+location.hash);}}catch(e){{}}}})();</script>\n")


OG_ZH_TITLE = 'Ave × $OFT 交易狂欢赛 第二季'
OG_ZH_DESC = '50,000 USDT 奖池！交易量排行榜前 300 名按名次分 30,000 USDT，冠军独得 6,000 USDT；交易满 200U 瓜分 10,000 USDT；加入官方社群交易满 20U 再分 10,000 USDT。'
head_zh = head.replace('<meta property="og:type" content="website">',
                       '<meta property="og:type" content="website">\n  <meta property="og:locale" content="zh_CN">\n'
                       + social_meta(SITE, 'assets/og-zh.png', OG_ZH_TITLE, OG_ZH_DESC, 'Ave × $OFT 交易狂欢赛第二季，50,000 USDT 交易赛总奖池')
                       + ALTERNATES + lang_script('zh', 'en', 'en/'), 1)
head_en = head.replace('<html lang="zh-CN">', '<html lang="en">', 1)
head_en = re.sub(r'<title>.*?</title>', f'<title>{i18n_en.TITLE}</title>', head_en)
head_en = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{i18n_en.DESCRIPTION}">', head_en)
head_en = re.sub(r'<meta property="og:title"[^>]*>', f'<meta property="og:title" content="{i18n_en.OG_TITLE}">', head_en)
head_en = re.sub(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{i18n_en.OG_DESCRIPTION}">', head_en)
head_en = head_en.replace('<meta property="og:type" content="website">',
                          '<meta property="og:type" content="website">\n  <meta property="og:locale" content="en_US">\n'
                          + social_meta(SITE + 'en/', 'assets/og-en.png', i18n_en.OG_TITLE, i18n_en.OG_DESCRIPTION, 'Ave × $OFT Trading Carnival Season 2, $50,000 prize pool')
                          + ALTERNATES + lang_script('en', 'zh', '../'), 1)
assert head_zh.count('og:image"') == 1 and 'og-en.png' in head_en and 'og-zh.png' not in head_en
assert '<html lang="en">' in head_en and 'og:locale' in head_zh and 'og:locale' in head_en

extra_css = (HERE / 'extra.css').read_text().replace('{{HERO_WIDE}}', data_uri(HERE / 'assets' / 'hero-wide.jpg', 'image/jpeg')).replace('{{HERO_TALL}}', data_uri(HERE / 'assets' / 'hero-tall.jpg', 'image/jpeg'))
body = (HERE / 'body.src.html').read_text()
for key, val in {
    'AVE_LOGO': ave_logo,
    'OFT_LOGO': data_uri(HERE / 'assets' / 'oft-logo.jpg', 'image/jpeg'),
    'TRADE_URL': TRADE_URL,
    'TRADE_DEEPLINK': TRADE_DEEPLINK,
    'CONTRACT': CONTRACT,
    'CHAIN': CHAIN,
    'TRADE_APP_LINK': TRADE_APP_LINK,
    'TRADE_ANDROID_LINK': TRADE_ANDROID_LINK,
    'COMMUNITY_GROUP_ID': COMMUNITY_GROUP_ID,
    'BRIDGE_URL': BRIDGE_URL,
    'BRIDGE_DEEPLINK': BRIDGE_DEEPLINK,
    'BRIDGE_APP_LINK': BRIDGE_APP_LINK,
    'PRIZE_ROWS': ''.join(prize_rows),
    'BOARD_ROWS': board_rows,
    'COMMUNITY_JOIN': community_join(),
    'SETTLEMENT': SETTLEMENT.read_text().strip() if SETTLEMENT.exists() else 'null',
}.items():
    body = body.replace('{{' + key + '}}', val)
assert '{{' not in body

# 英文版：逐条替换，一条都不能落空
body_en = body
# 英文版换英文提示的入群卡片
_zh_card, _en_card = data_uri(COMMUNITY_CARD, 'image/jpeg'), data_uri(COMMUNITY_CARD_EN, 'image/jpeg')
assert body_en.count(_zh_card) == 1
body_en = body_en.replace(_zh_card, _en_card)
for zh, en in i18n_en.PAIRS:
    assert zh in body_en, f'英文对照表这条在页面里找不到（中文改过了？）：{zh[:60]}'
    body_en = body_en.replace(zh, en)
for pat, rep in i18n_en.POST:
    body_en = re.sub(pat, rep, body_en)
CJK = re.compile(r'[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]+')
visible = re.sub(r'data:[^"\')]+', '', body_en)
visible = re.sub(r'^\s*//.*$|\s//\s.*$', '', visible, flags=re.M)  # 脚本注释不上页面
left = sorted({m for m in CJK.findall(visible) if not any(m in a or a in m for a in i18n_en.ALLOWED_CJK)})
assert not left, f'英文版还剩中文：{left}'
# 英文版金额一律 $（12/05 海外 KOL 看不懂 U / U+）：页面文字和脚本里都不能再有「数字 U」「U+」「' U'」
u_left = sorted(set(re.findall(r"[\d—][\d,.]*\s?U\b(?!SD)|\bU\+|' U'|\bU \(USDT\)|\bU means", visible)))
assert not u_left, f'英文版还有 U 写法：{u_left}'

# 品牌名一律写 Ave，不写 AVE（12/05 Alex 定）：中英两版去掉内嵌图片数据后，任何位置出现独立的 AVE 都构建失败
for _name, _h in (('中文版', head_zh + body), ('英文版', head_en + body_en)):
    _bad = re.findall(r'(?<![A-Za-z0-9_+/])AVE(?![A-Za-z0-9_+/=])', re.sub(r'data:[^"\')\s]+', '', _h))
    assert not _bad, f'{_name}出现大写 AVE（品牌名要写 Ave）：{len(_bad)} 处'

for path, h, b in ((OUT_DIR / 'index.html', head_zh, body), (OUT_DIR / 'en' / 'index.html', head_en, body_en)):
    path.parent.mkdir(parents=True, exist_ok=True)
    out = h + extra_css + '\n  </style>\n</head>\n' + b
    path.write_text(out)
    print(path, len(out), 'bytes')
