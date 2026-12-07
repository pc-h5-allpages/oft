#!/bin/bash
# 国内版发布（12/07 起双域名）：ave.ai 国内被墙，同一份页面另发一份到 alexmarketing001/oft-s2-cn，域名 oft.aveai.trade。
# 用法：本仓库改完、build_page.py 生成并推送 referral-race01 后，再跑 ./deploy_cn.sh（推送用公司账号 alex-dev-002，它是 alexmarketing001 管理员；Alex-3336 没有这个组织的权限）。
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
CN="${OFT_CN_DIR:-$HERE/../oft-s2-cn}"
SITE="https://oft.aveai.trade/"
[ -d "$CN/.git" ] || git clone -q https://github.com/alexmarketing001/oft-s2-cn.git "$CN"
git -C "$CN" pull -q --rebase origin main 2>/dev/null || true
OFT_SITE="$SITE" OFT_OUT="$CN" python3 "$HERE/build_page.py" >/dev/null
mkdir -p "$CN/assets"
cp "$HERE/assets/og-zh.png" "$HERE/assets/og-en.png" "$CN/assets/"
printf 'oft.aveai.trade' > "$CN/CNAME"
cat > "$CN/README.md" <<'MD'
# Ave × $OFT 交易狂欢赛第二季 · 国内域名版

https://oft.aveai.trade/ （ave.ai 国内被墙，12/07 起与 https://referral-race01.ave.ai/ 同时启用）

本仓库只放生成好的页面，**不要直接改**：源码在 pc-h5-allpages/oft（body.src.html / build_page.py），改完在那边跑 `./deploy_cn.sh` 同步过来。
MD
cd "$CN"
git add -A
if git diff --cached --quiet; then echo "国内版无变化"; exit 0; fi
git -c user.name=Alex-3336 -c user.email="$(git -C "$HERE" log -1 --format=%ae)" commit -q -m "同步 pc-h5-allpages/oft $(git -C "$HERE" rev-parse --short HEAD)"
gh auth switch --user alex-dev-002 >/dev/null 2>&1
git -c http.postBuffer=524288000 push -q origin HEAD:main; rc=$?
echo "国内版已推送 rc=$rc → $SITE"
