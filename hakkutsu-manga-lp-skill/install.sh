#!/bin/bash
# ハックツ就職のマンガ記事LPスキル（hakkutsu-manga-lp）を ~/.claude/skills/hakkutsu-manga-lp/ に入れる。
#   curl -fsSL https://raw.githubusercontent.com/taiga-hado/hado-skills/main/hakkutsu-manga-lp-skill/install.sh | bash
set -e
RAW="https://raw.githubusercontent.com/taiga-hado/hado-skills/main/hakkutsu-manga-lp-skill"
D="$HOME/.claude/skills/hakkutsu-manga-lp"
mkdir -p "$D/references" "$D/templates" "$D/scripts" "$D/assets/examples"
for f in SKILL.md references/rules.md references/axes.md references/prompts.md references/example_sekoukanri_prompts.py \
  templates/index.html scripts/gen_image.py scripts/to_jpg.py assets/logo.png assets/cta.png \
  assets/examples/sekoukanri_fv.jpg assets/examples/sekoukanri_m2.jpg assets/examples/sekoukanri_m5.jpg \
  assets/examples/sekoukanri_e01.jpg assets/examples/sekoukanri_shikumi.jpg assets/examples/sekoukanri_chars.png; do
  curl -fsSL "$RAW/$f" -o "$D/$f"
done
chmod +x "$D/scripts/"*.py
python3 -c "import PIL" 2>/dev/null && echo "✔ Pillow あり" || echo "✖ Pillow を入れてください（pip3 install pillow）"
[ -n "$OPENAI_API_KEY" ] || grep -q OPENAI_API_KEY ~/.zshrc 2>/dev/null && echo "✔ OPENAI_API_KEY あり" || echo "△ OPENAI_API_KEY なし（Higgsfield のコネクタで画像を作るなら不要）"
echo "入れました: $D（Claude Codeで「営業職のマンガ記事LPを作って」「/hakkutsu-manga-lp」で使えます）"
