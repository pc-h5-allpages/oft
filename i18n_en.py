"""英文版对照表（build_page.py 用）：中文页面按下面的 (中文, 英文) 逐条替换生成 en/index.html。
规则：每条中文必须在页面里找得到，找不到就构建失败（防止中文改了英文没跟上）；替换完不能再剩中文（社群名、语言切换「中文」除外）。
口径：交易量 = 买入 + 卖出（buy + sell），不写 net buy。
英文写法（12/05 海外 KOL 看不懂 U / U+）：金额一律写 $100，不写 100 U；门槛写 ≥ $200 或 at least $200，不写 200 U+；
用地道英文重写，不逐字翻译。构建时检查英文版不能再出现「数字 + U」或「U+」。
"""

TITLE = "Ave × $OFT Trading Carnival Season 2 | $50,000 Prize Pool"
DESCRIPTION = ("Trade official $OFT on Anubis Chain on Ave.ai. The top 300 by volume win $30,000 by rank ($6,000 for 1st), "
               "trade ≥ $200 to share $10,000, and join the official $OFT Ave community and trade ≥ $20 to share another $10,000. "
               "Dec 5, 2026 18:00 – Dec 15, 18:00 (UTC+8).")
OG_TITLE = "Ave × $OFT Trading Carnival Season 2"
OG_DESCRIPTION = ("$50,000 prize pool! The top 300 by volume win $30,000 by rank, with $6,000 for 1st. Trade ≥ $200 to share $10,000, "
                  "and join the official community and trade ≥ $20 to share another $10,000.")

# 顺序有讲究：长句、带标签的整段放前面，短词放后面，避免短词先把长句拆坏。
PAIRS = [
    # ---------- 顶栏 / 首屏 ----------
    ('<a class="lang-switch" href="en/" hreflang="en" lang="en" data-lang="en" aria-label="Switch to English">EN</a>',
     '<a class="lang-switch" href="../" hreflang="zh-CN" lang="zh-CN" data-lang="zh" aria-label="切换到中文">中文</a>'),
    ('跳转至活动内容', 'Skip to event details'),
    ('aria-label="打开 Ave.ai 官网"', 'aria-label="Open Ave.ai"'),
    ('alt="OFT 官方 Logo"', 'alt="OFT official logo"'),
    ('aria-label="活动导航"', 'aria-label="Event navigation"'),
    ('>交易榜单</a>', '>Leaderboard</a>'),
    ('<a href="#rewards">奖励分配</a>', '<a href="#rewards">Rewards</a>'),
    ('<a href="#participate">参与方式</a>', '<a href="#participate">How to join</a>'),
    ('<a href="#rules">参赛规则</a>', '<a href="#rules">Rules</a>'),
    ('$OFT 官方 X <span', '$OFT on X <span'),
    ('AVE × $OFT · 第二季', 'AVE × $OFT · Season 2'),
    ('<h1 id="event-title">交易狂欢赛</h1>', '<h1 id="event-title">Trading Carnival</h1>'),
    ('<p class="hero-pool"><b>50,000</b><span>USDT 交易赛总奖池</span></p>', '<p class="hero-pool"><b>$50,000</b><span>total prize pool</span></p>'),
    ('<em>活动时间</em>2026.12.05 18:00 — 12.15 18:00（UTC+8）', '<em>Event period</em>Dec 5, 2026 18:00 — Dec 15, 18:00 (UTC+8)'),
    ('>去交易 $OFT <span', '>Trade $OFT <span'),
    ('查看活动详情 <span', 'Event details <span'),
    ('<span>官方合约 · Anubis Chain</span>', '<span>Official contract · Anubis Chain</span>'),
    ('<span class="ts-scope">仅统计在 Ave.ai 交易 Anubis Chain 官方 $OFT</span>', '<span class="ts-scope">Only trades of official $OFT on Anubis Chain via Ave.ai count</span>'),
    ('>去交易 ↗</a>', '>Trade ↗</a>'),

    # ---------- 奖励分配 ----------
    ('<h2 id="rewards-title">奖励分配</h2><p>三项活动相互独立，符合条件可同时领取</p>',
     '<h2 id="rewards-title">Rewards</h2><p>Three independent rewards. Qualify for all three and you get all three.</p>'),
    ('>查看交易榜单</a>', '>View leaderboard</a>'),
    ('<span class="act-tag">活动一</span><h3>$OFT 交易量排行榜</h3><p>按有效累计交易量排名，前 300 名按名次分 30,000 U，冠军独得 6,000 U，上榜门槛 500 U</p>',
     '<span class="act-tag">Event 1</span><h3>$OFT Volume Leaderboard</h3><p>Ranked by total valid volume. The top 300 win $30,000 by rank, with $6,000 for 1st. Minimum $500 to rank.</p>'),
    ('活动一交易量排名奖励分配，总计 300 名，30,000 USDT', 'Event 1 leaderboard rewards: 300 places, $30,000 in total'),
    ('<th scope="col">排名</th><th scope="col">单人奖励</th><th scope="col">名额</th><th scope="col">奖励小计</th>',
     '<th scope="col">Rank</th><th scope="col">Reward each</th><th scope="col">Places</th><th scope="col">Subtotal</th>'),
    ('<th scope="row">合计</th>', '<th scope="row">Total</th>'),
    ('<div class="act-tag">活动二</div>', '<div class="act-tag">Event 2</div>'),
    ('<h3>交易瓜分池</h3>\n            <p>活动期间在 Ave.ai 交易 $OFT 满 <strong>200 U</strong>（买入金额加上卖出金额），即可按达标人数平分奖池，无需进入排行榜。</p>',
     '<h3>Trading Pool</h3>\n            <p>Trade at least <strong>$200</strong> of $OFT on Ave.ai during the event (buys + sells) and split the pool equally with everyone else who qualifies. No leaderboard rank needed.</p>'),
    ('<div class="act-tag">活动三</div>', '<div class="act-tag">Event 3</div>'),
    ('<h3>社群激励</h3>\n            <p>加入 $OFT 官方 Ave 社群，活动期间在 Ave.ai 交易 $OFT 满 <strong>20 U</strong>（买入金额加上卖出金额），收官时仍在群内，即可按达标人数平分奖池。</p>',
     '<h3>Community Reward</h3>\n            <p>Join the official $OFT Ave community, trade at least <strong>$20</strong> of $OFT on Ave.ai during the event (buys + sells), and still be in the community at the close to split the pool equally with everyone else who qualifies.</p>'),
    ('<p class="note">U 为 USDT 计价单位；最终获奖资格以活动结束后的系统及人工审核结果为准。</p>',
     '<p class="note">All amounts are in USDT ($1 = 1 USDT). Final eligibility is subject to system and manual review after the event.</p>'),

    # ---------- 入群卡片（build_page.community_join） ----------
    ('alt="$OFT 官方 Ave 社群「', 'alt="Official $OFT Ave community “'),
    ('」入群二维码"', '” QR code"'),
    ('<p class="join-title">加入 $OFT 官方 Ave 社群「', '<p class="join-title">Join the official $OFT Ave community “'),
    ('」</p>', '”</p>'),
    ('<li>把入群图片保存到相册（手机上长按图片，或点下方按钮）</li>', '<li>Save this image to your photos (long-press it on your phone, or tap the button below)</li>'),
    ('<li>打开 <b>Ave 手机 App 钱包页</b>，点「扫一扫」识别相册里的图片入群（微信、手机相机扫码无法加入）</li>', '<li>Open the <b>Wallet page in the Ave mobile app</b>, tap Scan and pick the image from your photos (WeChat or your phone camera won’t work)</li>'),
    ('<li>活动期间交易 $OFT 满 20 U，收官时仍在群内即可参与平分</li>', '<li>Trade at least $20 of $OFT during the event and stay in the community until the close to get your share</li>'),
    ('<span>保存入群图片</span>', '<span>Save image</span>'),
    ('打开 Ave App 一键入群 <span aria-hidden="true">↗</span>', 'Join in the Ave App <span aria-hidden="true">↗</span>'),
    ('<span class="join-or">打不开的话，按下面步骤扫码入群：</span>', '<span class="join-or">If the app doesn’t open, scan to join instead:</span>'),
    ("trade: '如未自动打开交易页：$OFT 合约已复制，在 Ave 搜索栏粘贴即可交易'", "trade: 'If the trading page didn’t open, the $OFT contract is copied. Paste it into Ave search to trade'"),
    ("joinApp: '如未自动打开社群：请保存入群图片，在钱包页「扫一扫」入群'", "joinApp: 'If the community didn’t open, save the image and use Scan on the Wallet page to join'"),
    ("joinWeb: '未检测到 Ave App：请先安装 Ave App，或保存入群图片扫码入群'", "joinWeb: 'Couldn’t open the Ave App. Install it first, or save the image and scan it to join'"),

    # ---------- 榜单 ----------
    ('<h2 id="board-title">活动一 · 交易量排名</h2><p id="board-sub">奖励覆盖前 300 名，上榜门槛 500 U；仅统计 Ave.ai 上 Anubis Chain 官方 $OFT 的交易</p>',
     '<h2 id="board-title">Event 1 · Volume Ranking</h2><p id="board-sub">Rewards go to the top 300; minimum $500 to rank. Only trades of official $OFT on Anubis Chain via Ave.ai count.</p>'),
    ('</svg>刷新榜单</button>', '</svg>Refresh</button>'),
    ('role="status" aria-live="polite">连接中</span><span>最近刷新：', 'role="status" aria-live="polite">Connecting</span><span>Last updated: '),
    ('aria-label="各奖励档位当前门槛"', 'aria-label="Current volume needed for each reward tier"'),
    ('<p class="th-value" id="th-10">交易满 <b>—</b> U</p><p class="th-tier">即可进入前 10 名，获得 <span>≥ 500 U</span> 奖励</p><p class="th-hint" id="th-10-hint">按当前第 10 名交易量计算</p>',
     '<p class="th-value" id="th-10">Trade $<b>—</b></p><p class="th-tier">to reach the top 10 and win <span>≥ $500</span></p><p class="th-hint" id="th-10-hint">Based on the current #10 volume</p>'),
    ('<p class="th-value" id="th-100">交易满 <b>—</b> U</p><p class="th-tier">即可进入前 100 名，获得 <span>≥ 50 U</span> 奖励</p><p class="th-hint" id="th-100-hint">按当前第 100 名交易量计算</p>',
     '<p class="th-value" id="th-100">Trade $<b>—</b></p><p class="th-tier">to reach the top 100 and win <span>≥ $50</span></p><p class="th-hint" id="th-100-hint">Based on the current #100 volume</p>'),
    ('<p class="th-value" id="th-300">交易满 <b>—</b> U</p><p class="th-tier">即可进入前 300 名，获得 <span>20 U</span> 奖励</p><p class="th-hint" id="th-300-hint">按当前第 300 名交易量计算</p>',
     '<p class="th-value" id="th-300">Trade $<b>—</b></p><p class="th-tier">to reach the top 300 and win <span>$20</span></p><p class="th-hint" id="th-300-hint">Based on the current #300 volume</p>'),
    ('门槛按当前榜单计算，且不低于 500 U 上榜门槛；其他用户继续交易后会上涨，最终以活动结束时的排名为准。',
     'Thresholds are based on the current leaderboard and never go below the $500 minimum. They rise as others keep trading; final ranks are set at the close.'),
    ('<h3 id="empty-title">榜单加载中</h3><p id="empty-description">正在获取最新排名。</p>', '<h3 id="empty-title">Loading leaderboard</h3><p id="empty-description">Fetching the latest ranking.</p>'),
    ('id="scroll-hint">在榜单内上下滑动查看前 50 名</p>', 'id="scroll-hint">Scroll within the table to see the top 50</p>'),
    ('aria-label="交易榜单表格，可滚动"', 'aria-label="Leaderboard table, scrollable"'),
    ('aria-label="交易量排名，公示前 50 名"', 'aria-label="Volume ranking, top 50 shown"'),
    ('<th scope="col">排名</th><th scope="col">钱包地址</th><th scope="col">累计交易量<small>U（USDT）</small></th><th scope="col"><span class="th-prefix">预计</span>奖励<small>U（USDT）</small></th>',
     '<th scope="col">Rank</th><th scope="col">Wallet</th><th scope="col">Total volume<small>USDT</small></th><th scope="col"><span class="th-prefix">Est. </span>reward<small>USDT</small></th>'),
    ('<span class="wallet-pending">待更新</span>', '<span class="wallet-pending">Pending</span>'),
    ('<span>已有 <b id="trader-count">—</b> 个地址参与 · 活动总交易量 <b id="total-volume">—</b> U</span><a href="#rewards">查看奖励分配</a>',
     '<span><b id="trader-count">—</b> addresses joined · Total volume $<b id="total-volume">—</b></span><a href="#rewards">View rewards</a>'),
    ('每个名额展示对应排名的预设奖励，U 为 USDT 计价单位。最终获奖资格以活动结束后的系统及人工审核结果为准。',
     'Each row shows the preset reward for that rank, in USDT. Final eligibility is subject to system and manual review after the event.'),
    ('请开启 JavaScript 以查看榜单更新。', 'Please enable JavaScript to see leaderboard updates.'),
    # build_page 里预生成的「其余名次」行
    ('第 51–300 名奖励见奖励分配表，榜单仅公示前 50 名，最终名次以活动结束后的审核结果为准。',
     'Rewards for ranks 51–300 are listed in the reward table. Only the top 50 are shown here; final ranks are subject to post-event review.'),

    # ---------- 参与方式 ----------
    ('<h2 id="participate-title">参与方式</h2><p>三步完成参赛，无需报名</p>', '<h2 id="participate-title">How to join</h2><p>Three steps, no sign-up needed</p>'),
    ('<li><h3>确认官方合约</h3><p>仅限 Anubis Chain 上的官方 $OFT</p></li>', '<li><h3>Check the official contract</h3><p>Only official $OFT on Anubis Chain counts</p></li>'),
    ('<li><h3>在 Ave.ai 进行交易</h3><p>AI 钱包或链钱包的有效交易均自动计入</p></li>', '<li><h3>Trade on Ave.ai</h3><p>Valid trades from AI wallets or on-chain wallets are counted automatically</p></li>'),
    ('<li><h3>三项活动同时参与</h3><p>交易满 500 U 冲击前 300 名，满 200 U 进瓜分池；加入官方社群并交易满 20 U 再分 10,000 U</p></li>',
     '<li><h3>Go for all three</h3><p>Trade ≥ $500 to compete for the top 300 and ≥ $200 to enter the Trading Pool. Join the official community and trade ≥ $20 to share another $10,000.</p></li>'),
    ('alt="OFT Logo">$OFT 官方合约</strong>', 'alt="OFT Logo">$OFT official contract</strong>'),
    ('aria-label="复制 OFT 合约地址"', 'aria-label="Copy OFT contract address"'),
    ('<span>复制合约</span>', '<span>Copy</span>'),
    ('>复制合约</button>', '>Copy contract</button>'),
    ('请核对网络与完整合约地址，其他网络或非官方合约的交易不计入统计。', 'Check the network and the full contract address. Trades on other networks or unofficial contracts do not count.'),
    ('>去 Ave 交易 $OFT <span', '>Trade $OFT on Ave <span'),

    # ---------- 规则 ----------
    ('<h2 id="rules-title">参赛规则</h2><p>请在参与前完整阅读</p>', '<h2 id="rules-title">Rules</h2><p>Please read in full before taking part</p>'),
    ('<h3>交易统计</h3><div><p>活动期间在 Ave.ai 交易 Anubis Chain 上的官方 $OFT（合约 <code>0x90ba17416946622b37a833580aaebb2512558858</code>），通过 AI 钱包或链钱包完成的有效交易均计入统计，按成交时的币价折算为 USDT。其他网络或非官方合约的交易不计入。</p>',
     '<h3>What counts</h3><div><p>Valid trades of official $OFT on Anubis Chain (contract <code>0x90ba17416946622b37a833580aaebb2512558858</code>) made on Ave.ai during the event, from AI wallets or on-chain wallets, are counted and converted to USDT at the price at execution. Trades on other networks or unofficial contracts do not count.</p>'),
    ('<h3>交易量排行榜</h3><div><p>单地址的有效交易量为买入额与卖出额之和（例：买入 10,000 U，卖出 5,000 U，交易量为 15,000 U）。有效交易量达到 <strong>500 U</strong> 才具备上榜资格，达标地址按有效交易量从高到低排名，奖励前 300 名。</p><p>交易量相同时，按地址首次达到该交易量的时间排序，先到者优先。</p>',
     '<h3>Volume Leaderboard</h3><div><p>An address’s valid volume is its buy amount plus its sell amount (e.g. buy $10,000 and sell $5,000 = $15,000 volume). Addresses need at least <strong>$500</strong> of valid volume to be ranked; qualifying addresses are ranked from highest to lowest volume and the top 300 are rewarded.</p><p>Ties are broken by who reached that volume first.</p>'),
    ('<h3>交易瓜分池</h3><div><p>活动期间的有效交易量（买入额加卖出额）达到 <strong>200 U</strong> 即可参与，按核验后的达标用户数平分 10,000 U，无需进入排行榜，可与排行榜奖励同时领取。</p>',
     '<h3>Trading Pool</h3><div><p>Reach at least <strong>$200</strong> of valid volume (buys + sells) during the event to take part. $10,000 is split equally among verified qualifying users. No leaderboard rank needed, and it can be won together with a leaderboard reward.</p>'),
    ('<h3>社群激励</h3><div><p>活动收官时（12/15 18:00）在 $OFT 官方 Ave 社群内，且活动期间的有效交易量（买入额加卖出额）达到 <strong>20 U</strong>，即可参与，按核验后的达标用户数平分 10,000 U，可与排行榜、交易瓜分池奖励同时领取。</p><p>社群激励按 Ave 账户统计，入群时间不限，开赛前已入群的用户同样计入；收官前退群的不计入。</p>',
     '<h3>Community Reward</h3><div><p>Be in the official $OFT Ave community at the close (Dec 15, 18:00 UTC+8) and reach at least <strong>$20</strong> of valid volume (buys + sells) during the event. $10,000 is split equally among verified qualifying users, and it can be won together with the leaderboard and Trading Pool rewards.</p><p>Counted per Ave account. It doesn’t matter when you joined, including before launch; anyone who leaves before the close is not counted.</p>'),
    ('<h3>公平参赛与审核</h3><div><p>同一 Ave 账户或同一设备关联的多个地址按同一用户核验：排行榜仅保留其中最高获奖名次，交易瓜分池与社群激励每位用户只计一份。</p><p>自成交、关联地址互相对敲等刷量行为经核实后，从有效交易量统计中剔除；确认作弊的用户取消本期全部获奖资格。因此取消的排行榜名额不递补，对应奖金并入交易瓜分池。</p>',
     '<h3>Fair play and review</h3><div><p>Multiple addresses linked to the same Ave account or device are treated as one user: only the highest leaderboard place is kept, and each user gets one share of the Trading Pool and the Community Reward.</p><p>Wash trading, such as self-trading or trading between linked addresses, is removed from valid volume once verified. Users confirmed to be cheating lose all rewards for this event. Leaderboard places removed this way are not refilled; their rewards go to the Trading Pool.</p>'),
    ('<h3>奖励发放</h3><div><p>活动结束后完成审核并公示获奖名单，公示后发放奖励，奖励以 USDT 等值空投形式发放至获奖地址。</p>',
     '<h3>Reward distribution</h3><div><p>After the event, results are reviewed and the winner list is published. Rewards are then airdropped to winning addresses as USDT-equivalent.</p>'),
    ('<h2 id="notice-title">注意事项</h2><dl><div><dt>合规声明</dt><dd>用户需遵守当地法律法规，平台不承担因参赛导致的税务或合规风险。</dd></div><div><dt>数据隐私</dt><dd>用户交易数据仅用于排名统计，未经允许不向第三方披露。</dd></div><div><dt>活动解释</dt><dd>活动所有解释权归 Ave.ai 官方所有。</dd></div></dl>',
     '<h2 id="notice-title">Notes</h2><dl><div><dt>Compliance</dt><dd>Users must comply with local laws and regulations. The platform is not responsible for any tax or compliance risks arising from participation.</dd></div><div><dt>Data privacy</dt><dd>Trading data is used only for ranking and is not disclosed to third parties without permission.</dd></div><div><dt>Interpretation</dt><dd>Ave.ai reserves the right of final interpretation of this event.</dd></div></dl>'),

    # ---------- 页脚 / 底栏 ----------
    ('<span>$OFT 交易狂欢赛 第二季</span>', '<span>$OFT Trading Carnival Season 2</span>'),
    ('href="#leaderboard">查看榜单</a>', 'href="#leaderboard">Leaderboard</a>'),

    # ---------- 脚本里的文字 ----------
    ("'距离活动开始' : '距离活动结束'", "'Starts in' : 'Ends in'"),
    ("showToast('合约地址已复制')", "showToast('Contract address copied')"),
    ("showToast('请长按或手动复制已选中的合约地址')", "showToast('Long-press or copy the selected contract address manually')"),
    ("download: 'OFT官方社群入群二维码.jpg'", "download: 'OFT-official-community-QR.jpg'"),
    ("showToast('如未开始下载，请长按图片保存到相册')", "showToast('If the download didn’t start, long-press the image to save it')"),
    ("address.textContent = '暂无排名'", "address.textContent = 'No rank yet'"),
    ("tip.textContent = '满 500 U 解锁';", "tip.textContent = 'Unlocks at $500';"),
    ("'第 ' + (publicRanks + 1) + '–300 名奖励见奖励分配表，榜单仅公示前 ' + publicRanks + ' 名，最终名次以活动结束后的审核结果为准。'",
     "'Rewards for ranks ' + (publicRanks + 1) + '–300 are listed in the reward table. Only the top ' + publicRanks + ' are shown here; final ranks are subject to post-event review.'"),
    ("'榜单未公示到第 ' + n + ' 名'", "'The leaderboard does not show #' + n + ' yet'"),
    ("'当前第 ' + n + ' 名交易量 ' + volumeFormat.format(current) + ' U'", "'Current #' + n + ' volume: $' + volumeFormat.format(current)"),
    ("'当前上榜不足 ' + n + ' 人，达到上榜门槛即可'", "'Fewer than ' + n + ' ranked so far. Reach the $500 minimum to get in'"),
    ("replaceChildren('交易满 ', strong, ' U')", "replaceChildren('Trade $', strong)"),
    ("const clockFormat = new Intl.DateTimeFormat('zh-CN',", "const clockFormat = new Intl.DateTimeFormat('en-GB',"),
    ("const moneyParts = v => { const u = document.createElement('small'); u.textContent = 'U'; return [volumeFormat.format(v), u]; };",
     "const moneyParts = v => ['$' + volumeFormat.format(v)];"),
    ("textContent = o.final ? o.finalTag : '实时';", "textContent = o.final ? o.finalTag : 'Live';"),
    ("textContent = '当前达标人数';", "textContent = 'Qualified now';"),
    ("textContent = '按当前人数每人约得';", "textContent = 'Est. share each';"),
    ("finalTag: '已定格', time: Date.now(), timeLabel: '更新于 ',", "finalTag: 'Final', time: Date.now(), timeLabel: 'Updated ',"),
    ("note: '人数随交易实时变化，最终以活动结束后核验的人数为准',", "note: 'The count changes as people trade. The split uses the verified count after the event',"),
    ("emptyNote: '目前还没有地址达标，交易满 200 U 即可参与瓜分。',", "emptyNote: 'No address has qualified yet. Trade $200 or more to get a share.',"),
    ("finalTag: '已定稿', time: Number.isFinite(c.checkedAt) ? c.checkedAt : null, timeLabel: '核对于 ',", "finalTag: 'Final', time: Number.isFinite(c.checkedAt) ? c.checkedAt : null, timeLabel: 'Checked ',"),
    ("note: c.final ? '已按收官时（12/15 18:00）的社群成员定稿，最终以核验后的人数为准' : '社群成员约每 10 分钟核对一次，收官时仍在群内才计入，最终以核验后的人数为准',",
     "note: c.final ? 'Final: based on community members at the close (12/15 18:00); the split uses the verified count' : 'Membership is checked about every 10 minutes; you must still be in the community at the close. The split uses the verified count',"),
    ("emptyNote: '目前还没有用户达标，加入社群并交易满 20 U 即可参与瓜分。',", "emptyNote: 'No one has qualified yet. Join the community and trade $20 or more to get a share.',"),
    ("upcoming ? '活动尚未开始' : '暂无排名'", "upcoming ? 'Not started yet' : 'No rankings yet'"),
    ("'活动开始后榜单定时更新，敬请关注。'", "'The leaderboard updates regularly once the event starts.'"),
    ("'当前暂无符合条件的交易记录，榜单定时更新。'", "'No qualifying trades yet. The leaderboard updates regularly.'"),
    ("(shown >= TOTAL_PRIZE_RANKS ? '公示全部 300 个获奖名次' : '榜单公示前 ' + shown + ' 名，奖励覆盖前 300 名') + '，上榜门槛 500 U；仅统计 Ave.ai 上 Anubis Chain 官方 $OFT 的交易'",
     "(shown >= TOTAL_PRIZE_RANKS ? 'All 300 reward places shown' : 'Top ' + shown + ' shown, rewards cover the top 300') + '; minimum $500 to rank. Only trades of official $OFT on Anubis Chain via Ave.ai count.'"),
    ("'在榜单内上下滑动查看前 ' + shown + ' 名'", "'Scroll within the table to see the top ' + shown"),
    ("'交易量排名，公示前 ' + shown + ' 名'", "'Volume ranking, top ' + shown + ' shown'"),
    ("'（UTC+8）'", "' (UTC+8)'"),
    ("frozen() ? '活动已结束 · 榜单已定格' : '自动刷新 · 每 30 秒'", "frozen() ? 'Event ended · Leaderboard final' : 'Auto-refresh · every 30 s'"),
    ("status.textContent = '开赛后公布'", "status.textContent = 'Available after launch'"),
    ("textContent = '开赛前为上榜门槛'", "textContent = 'Minimum to qualify before launch'"),
    ("status.textContent = '正在刷新'", "status.textContent = 'Refreshing'"),
    ("hasSnapshot ? '刷新失败 · 显示上次结果' : '暂时无法获取'", "hasSnapshot ? 'Refresh failed · showing last result' : 'Unavailable'"),
    ("emptyTitle.textContent = '暂时无法获取榜单'", "emptyTitle.textContent = 'Leaderboard unavailable'"),
    ("emptyDescription.textContent = '请稍后点击“刷新榜单”重试。'", "emptyDescription.textContent = 'Please tap “Refresh” to try again later.'"),
    ("new Intl.DateTimeFormat('zh-CN'", "new Intl.DateTimeFormat('en-US'"),
    ("unit.textContent = ' U';\n      volume.append(volumeFormat.format(row.volume), unit);",
     "unit.textContent = '$';\n      volume.append(unit, volumeFormat.format(row.volume));"),
    ("reward.textContent = countFormat.format(rewardForRank(position)) + ' U';",
     "reward.textContent = '$' + countFormat.format(rewardForRank(position));"),
]

# 对照表替换完再做：build_page 生成的奖励表、奖池金额、榜单预生成行里的「数字 + U」改成 $数字
POST = [
    (r'([\d,]+)<span class="unit">U</span>', r'$\1'),
    (r'reward-cell">([\d,]+) U</td>', r'reward-cell">$\1</td>'),
]

# 英文版里允许保留的中文：社群真实名字、切换回中文的按钮
ALLOWED_CJK = ("欧皇", "中文", "切换到中文")
