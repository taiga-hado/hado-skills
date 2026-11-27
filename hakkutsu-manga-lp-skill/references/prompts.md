# 画像プロンプトの部品

プロンプトは英語で書き、画像に入れる日本語だけ日本語で書く。手本の全文は `example_sekoukanri_prompts.py`。

## マンガ1ページ ＝ STYLE ＋ キャラ固定文 ＋ ページ本文 ＋ RULES

### STYLE（青年漫画・男性向けの手本。色だけ職種に合わせて変えてよい）
```
A full page of a Japanese SEINEN manga (gritty, cool, cinematic young-adult work drama), vertical web-advertorial page.
Bold confident black ink lines, heavy blacks, screentone, dramatic lighting. Limited palette: black, white, greys,
with SAFETY YELLOW (#FFE100) and GREEN (#66B72E) accents. NO navy, NO gold-brown sepia unless stated.
CAMERA: use cinematic manga angles — extreme ultra-wide fisheye LOW ANGLES, high top-down shots, extreme close-ups, foreshortened hands thrust at the viewer.
PAGE LAYOUT — critical: panels cut by clean black borders with thin white gutters, but they must NOT be equal rectangles in a grid.
Cut it like a real manga page: SLANTED diagonal borders, wedge and trapezoid panels, clearly different panel sizes, one big dominant panel,
panels overlapping, and characters' heads, hands BREAKING OUT over panel borders. Bleed to the page edges, no outer margin.
READING ORDER: Japanese, right-to-left, top-to-bottom. The first speaker and first panel are on the RIGHT.
EXPRESSIONS BIG AND VARIED, never neutral: blue vertical despair lines, jaw drops, sweat drops, starry eyes, smug grins, comedic chibi (SD) reactions where stated.
White speech bubbles with black outlines and VERTICAL Japanese text; jagged burst bubbles for shouts, small wobbly bubbles for muttering.
```

### キャラ固定文（毎ページ同じ文を入れる＋キャラシートを参照画像に）
```
YUTO (same as the reference sheet): Japanese man, 23, slim, messy black mop hair over his forehead, slightly droopy eyes, grey hoodie.
REN (same as the reference sheet): Japanese man, 26, tall, tanned, two-block short hair, sharp confident eyes. At work: ... Off duty: ...
```
場面で服が変わるページは冒頭に `IMPORTANT: this whole page takes place in ... REN is OFF DUTY: black T-shirt, NO hard hat` のように明記する（書かないと作業着に戻る）。

### RULES（必ず最後に）
```
Render ONLY the Japanese texts listed, spelled exactly, every character perfectly formed and legible; no bubble left empty.
Do NOT add any other text, caption, sign, logo, watermark, page number or English.
```

### ページ本文の書き方
```
3 panels.
PANEL 1 (tall vertical panel taking the whole RIGHT half): （場面・カメラ・表情）. Bubble: （セリフ）
PANEL 2 (top LEFT, slanted bottom border): ...
PANEL 3 (bottom LEFT, wedge-shaped): ...
```
- 1コマのセリフは20字前後まで。長いと崩れる
- 見せ場は「dominant panel, ~60-70% of the page」＋白の極太縦書き（`Huge pure-white extra-bold VERTICAL lettering: 〇〇`）
- 数字の見せ場はスマホ画面のアップ（`extreme close-up of the phone screen showing: 年収 5,200,000円`）

## キャラシート
```
Character reference sheet, Japanese seinen manga style, white background. Two characters side by side, each shown
front view, side view, full body, and three expressions (smile, shock, determined). {キャラ固定文}. No text.
```
サイズは横長（1536×1024）。

## FV（獲得型ポスター）
```
A cinematic advertising poster, Japanese seinen manga illustration rendered with photographic grit, vertical.
{先輩キャラ} {職種らしい場所で、超広角の煽り、手や道具がカメラに迫る、自信のある表情}.
Typography (huge, heavy, pure white, extra-bold Japanese gothic): {職種名を縦書き大} / {訴求軸の大見出し} / {条件3点を小さく横書き}.
A gold medal badge: RANKING No.1 {〇〇求人数}. A green circle: 平均年収 93万円 UP. A bottom band: 入社まで完全無料.
Leave the top 12% calm and dark for a logo. {RULES}
```
ロゴは後から合成する（AIに描かせない）。

## 教育パート（記事本文の図解）
黒地版（現実・問題提起）：
```
A bold Japanese advertorial article image, portrait, for a smartphone. Background solid near-black (#1E1E1E).
Huge white extra-bold Japanese gothic headline with a rough yellow (#FFE100) brush highlight behind the key word.
{リスト・アイコン・象徴的なイラスト（例：割れたヘルメット9個と光る黄色1個）}.
{先輩キャラ} in the lower right corner with a speech bubble: {一言}.
Render ONLY the Japanese texts listed ... (RULES)
```
白地版（しくみ・理由・流れ）：
```
A clean Japanese explainer INFOGRAPHIC, portrait, for a smartphone article. White / very pale green background,
a solid green (#3F9B3A) header band with a huge white headline, rounded cards with thin green borders, yellow (#FFE100)
label chips, orange (#F26B1D) for the single most important phrase, numbered green circles for points, a yellow bottom band
with the closing line. Friendly manga-style people. (RULES)
```
しくみ図解は必ず「あなた → ハックツ就職 for 〇〇 → 〇〇に強いエージェントA〜D（それぞれ🔒非公開求人）→ あなたに最適な〇〇求人」の形（手本 `assets/examples/sekoukanri_shikumi.jpg`）。

## 文字の誤字を直すとき
元画像を参照に渡して：
```
Keep this image exactly the same — composition, characters, colors, panel borders. Only fix the Japanese text:
change 「誤」 to 「正」. Do not change anything else.
```
