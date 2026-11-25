---
name: hado-saiyo-lp
description: |
  株式会社HADO「自社」の採用LP（hado-recruit.vercel.app/lp/<slug>）を、インフルエンサー・映像・AIマーケター（未経験/経験者）LPと同じポスター調のトンマナで作るスキル。
  「HADOの採用LP」「自社採用のLP」「〇〇職の採用LPを作って」「この訴求でLPを」「/lp/〇〇を作って」「/hado-saiyo-lp」と言われたら必ず使う。
  訴求（職種・ターゲット・コピー）を受け取り、セクション画像の生成→HTML組み→スマホ表示のスクショとプレビューURLで見せるところまでやる。
  ※ 他社（ジカ採等の直採クライアント）の採用LPは saiyo-lp スキルを使う。こちらは使わない。
---

# HADO自社採用LPスキル（hado-saiyo-lp）

訴求を受け取って、**既存4本と同じトンマナのLP**を作り、スマホで見た姿を返す。
手本（すべて本番公開中・リポジトリ taiga-hado/hado-recruit）：

| LP | URL | 特徴 |
|---|---|---|
| インフルエンサー採用 | /lp/influencer | SNS系の基本形。年次別年収グラフ・1日の流れ・メンバー写真 |
| 映像制作の経験者 | /lp/eizo | 経験者の「前の経験がどう効くか」を画像1枚で |
| AIマーケター（未経験） | /lp/ai-marketer-entry | 「主張→数字」・未経験の不安を研修で先に消す |
| AIマーケター（経験者） | /lp/ai-marketer-pro | いちばん新しい形。比較図・代表の顔つきCTA。**土台はこれをコピーする** |

デザインと仕組みは決まっている。変えるのは**訴求・画像・文言だけ**。

---

## 0. 先に読む（毎回）
1. このフォルダの `rules.md`（ダメ出し台帳）と `references/banned.md`（禁止リスト）
2. `references/facts.md`（書いてよい会社の事実）。**数字は変わる**ので、使う前に hado-recruit の main を pull して、いちばん新しいLP（`lp/ai-marketer-pro/index.html` など）の募集要項・数字と食い違いがないか見る。食い違い・facts.md に無い数字は【要確認】にして田中に聞く
3. hado-recruit を最新にする：`git switch main && git pull`（無ければ `git clone https://github.com/taiga-hado/hado-recruit.git`。権限が無ければ田中に招待を頼む）

## 1. 訴求を受け取る（足りない所だけ聞く・1回に3問まで）
最低限これがあれば作り始められる。無い項目は既存LPの値を仮で入れ、**【仮】と明示して**後で確認する。

| 項目 | 例 |
|---|---|
| 職種名（広告と同じ呼び名） | SNSマーケター／AIマーケター |
| 表に出す「〇〇採用」 | インフルエンサー採用／AIマーケター経験者採用 |
| ターゲット（今の仕事・年齢感）と**一番の不安** | 代理店の広告マーケター・「事業づくりの経験がない」 |
| メインコピー（1行） | 「こだわりすぎる、を採用する。」 |
| FVの数字1つ | 平均年収840万円／想定年収700万〜1,200万円 |
| 給与・応募条件・選考 | 年俸420万〜1,200万円・社会人経験1年以上・面談→実務体験→内定 |
| 面談担当・流入元 | 代表 田中（CTAを顔つきにする）／Meta広告 |
| slug | 英小文字・数字・ハイフン（例 `pr-planner`） |

コピーを頼まれたら3案出して1つ推す（理由1行）。

## 2. 構成を決める（順番の原則）
原則は2つ：**主張のすぐ後に証拠**／**その職種の最大の不安は、理由より先に消す**。
標準の並び（手本 ai-marketer-pro）。職種に合わないものは抜く・入れ替える：

1. **FV**（画像そのもの＋HTMLのCTA）
2. **主張→証拠**：その職種でHADOに来ると何が変わるか（比較図・範囲図）→ すぐ下に数字（会社・事業の実績）
3. **最大の不安を消す**：未経験なら研修（MBC）、経験者なら「前の経験がどう効くか」、個人活動なら「アカウントは続けていい」
4. **理由／仕事の中身**（AIと人の分担・ツール・1本ができるまで 等）
5. **研修**（MBC の一部公開。「〇〇研修があります」の前置き→ロゴ→講義写真→全体像→スライド横スワイプ→全22枚へ）
6. **キャリア**（年次のステップ）
7. **こんな人を、探しています。**（5項目前後。「こだわる」「つい細部まで」系を必ず1つ）
8. **メンバー**（イニシャル・入社年・前職・担当・年収＋一言）
9. **年収**（年次別平均年収グラフ＋昇給。経験者向けは想定年収＋昇給タイル）
10. **代表メッセージ**（短く＋プロフィール）
11. **働く場所・会社の数字**（中目黒・55名・25歳・女性50%・働き方）
12. **募集要項**（HTMLの表）→ CTA
13. **選考の流れ** → **よくある質問** → **クロージング**（画像＋1行＋CTA）＋追従CTA

構成に迷ったら、作る前に箇条書きで構成案を見せて1回だけ確認を取る（田中が「先に構成を見たい」と言う職種がある）。

## 3. トンマナ（変えない）

### 色・書体（CSSは手本の `<style>` をそのまま使う）
- 紙：`--paper:#E6E7EA` に細いグリッド線（横120px・縦60px）。外側の背景 #d6d8dc。ページ幅は最大480px（PCでもスマホ幅の縦長ポスターを中央に）
- 文字 `--ink:#111`・補足 #555・箱 #F4F5F7・**青 `--blue:#1E4FE0` だけ**がアクセント（他の色は足さない）
- 英字ラベル：Archivo 800（`.label` 青地白文字・`TRAINING` `POSITION` など大文字）
- 見出し：Noto Sans JP 900・32px・2行（`.h2`、強調語は `<em>` で青）
- 枠：1px の黒線。**角丸はCTAボタン（ピル型）だけ**。影はボタンの下影だけ

### 本文の強調
- マーカー `<span class="mk">…</span>`＋太字 `<strong>`。1セクションに1〜2か所
- 画像の下に添える1〜2行は `<p class="pt">`、言い切りたい一言は青帯 `<p class="band">…<span class="y">…</span></p>`
- カード内で `<b>` を強調に使わない（`display:block` で改行する）

### 画像生成ベース（いちばん大事）
- **FV と主要セクションは「ポスター調の1枚画像」**で作る。HTMLで組むのは CTA・ロゴ・フォーム・募集要項・FAQ・選考の流れ・数字タイル・グラフ・メンバー欄だけ
- **HTMLのカード・アイコンを並べた組み方は安っぽいのでNG**（2026-11-13 田中）。説明が3行を超えたら画像にする（2026-11-17「テキストすぎて見づらい」）
- 画像セクションの型：
  ```html
  <section><div class="wrap">
    <h2 class="vh">（画像の見出しと同じ文）</h2>
    <div class="kv"><img src="/lp/<slug>/images/xxx.webp" alt="（画像内の文字を全部）" width="1080" height="1350" loading="lazy"></div>
    <p class="pt">補足を1〜2行。<span class="mk">一番言いたい所</span>。</p>
  </div></section>
  ```
  画像の文字は検索・読み上げに乗らないので、**h2.vh と alt に画像内の文字をすべて書く**

### 画像の作り方（4本の共通ルール）
- **FV（9:16の縦長）**：雑誌表紙風。人物1人（明るく綺麗・20代・黒ジャケットなど都会的・カラー）＋上に極太の黒ゴシックで「〇〇採用」（2行）＋青い箱に数字（平均年収など）＋小さな青箱に職種名／対象＋下にメインコピー2行（キーワードだけ青）＋左下に小さな説明2〜3行＋右側に小さな英字（REAL VOICE など）。左上に「HADO」ロゴ
- **セクション（4:5・1080×1350）**：グレーの紙＋グリッド＋四隅の青い長方形のアクセント。上半分に極太の見出し2行（キーワードだけ青）。下半分に図（左右比較・矢印・リスト・数字）と**人が働いている写真**
- **人を入れる**：FV以下も、人が小さく働いている場面（中〜引きの画角・複数人・オフィス・ノートPC/スマホ/ホワイトボード）を各セクションに。人物1人のアップを並べない。モノクロ・暗いトーンはNG
- **入れない**：アイコン・3D・イラスト調のFV、意味のない記号（「9:16」など）、取引先ロゴ、ネオン・紫グラデ、他の色
- **日本語は誤字が出る**（肩代わり→肉代わり 等）。生成後に必ず拡大して1字ずつ確認し、崩れていたら作り直す。文字は詰め込まない（見出し2行＋短い語句数個まで）
- 良い案が出たら、それを参照画像に渡して差分だけ直す。重ねて編集しすぎると劣化するので、2〜3回で崩れたらゼロから作り直す
- **代表の写真は実写真**（`lp/ai-marketer-entry/images/ceo-face.webp`・`msg.webp`）を使い、AIで描き直さない（顔が変わる）
- **メンバー**は、実名・実在の写真を使うときは本人の了承を確認。無ければ人物イラスト（小物だけでなく人の雰囲気が分かるもの）にして「※イラストはイメージです」と注記

### 生成コマンド
`scripts/gen_image.py`（OpenAI gpt-image-2。`OPENAI_API_KEY` を環境変数か ~/.zshrc に）：
```bash
S=~/.claude/skills/hado-saiyo-lp/scripts
# セクション（手本の画像を参照に渡すと、紙・グリッド・青の置き方が揃う）
python3 $S/gen_image.py work/gap.png "（下のプロンプト）" --size 1024x1280 --ref lp/ai-marketer-pro/images/gap.webp
# FV（ロゴの形を合わせるため lp/influencer/images/logo.png も渡す）
python3 $S/gen_image.py work/fv.png "（下のプロンプト）" --size 1024x1824 --ref lp/ai-marketer-pro/images/fv.webp lp/influencer/images/logo.png
# 仕上げ：webp にして lp/<slug>/images/ へ（幅 FV 1500px・セクション 1080px）
python3 $S/to_webp.py work/gap.png lp/<slug>/images/gap.webp --width 1080
```
サイズが通らないときは `--size 1024x1536` で作り、to_webp で幅を合わせる。Higgsfield（gpt_image_2 系・9:16/4:5・quality high）でもよい。

プロンプトの型（日本語の文字は「」で正確に渡す）：
```
Japanese recruiting poster, editorial magazine layout. Light gray paper background (#E6E7EA) with thin black grid lines,
small solid blue (#1E4FE0) rectangles as accents at the corners. No other colors except black, white, gray and that blue.
Top: huge ultra-bold black Japanese gothic headline in 2 lines:「…」「…」, the word「…」in blue.
Middle: <図の説明：左右比較なら 左に灰色の見出し箱「…」右に青い見出し箱「…」、間に青い矢印>.
Photos: bright, colorful, natural photos of young Japanese office workers (20s, stylish, Korean-like look) working in a modern office
in Nakameguro, shown small and mid-distance, several people, laptops / smartphones / whiteboard. Not monochrome, not dark.
Bottom: short labels separated by thin lines:「…」「…」「…」.
Clean Swiss grid, generous margins, crisp Japanese text exactly as given, no icons, no 3D, no extra text.
```

## 4. 組む
1. `lp/ai-marketer-pro/` を `lp/<slug>/` にコピー（SNS系の年収グラフや1日の流れが要るなら `lp/influencer/` から該当セクションを持ってくる）
2. `<head>`：title「〇〇募集｜株式会社HADO」・description・og:title・og:image・`<link rel="preload">` を差し替え。`apply.js` の `data-lp="<slug>"`・`data-tracks`（中途は `chuto`）。Metaピクセル（fbq）の行はそのまま残す
3. 画像パスは**すべて `/lp/<slug>/images/...`**（相対パス・他LPのフォルダ参照はNG。使い回す画像も自分のフォルダへコピー）。`width` `height` を実寸で入れる
4. CTA はすべて `<a class="btn" href="#apply" data-apply>`。FV直下・募集要項の後・クロージング・追従の4か所。文言は「まずは話を聞いてみる」、代表が面談するLPは手本の `.btn-ceo`（代表の顔写真＋「1分で予約完了／30分・オンライン面談／代表の田中とカジュアル面談する」）。外部URLに飛ばさない
5. 年収の数字（平均年収・年次別）を出すときは「〇〇職に携わるメンバーの平均」と注記する
6. `lps.js` の LPS に1行足す：`{ slug, title, target, tracks, image }`

## 5. 見せる（ここまでが1セット）
```bash
cd hado-recruit && python3 -m http.server 4173 &     # 画像が /lp/<slug>/images/ で読めるようにリポジトリのルートで配信
node ~/.claude/skills/hado-saiyo-lp/scripts/check.mjs http://localhost:4173/lp/<slug>/index.html   # 320〜430pxで「全幅OK」まで直す
node ~/.claude/skills/hado-saiyo-lp/scripts/shot.mjs  http://localhost:4173/lp/<slug>/index.html lp/<slug>/shots
```
- `shots/sp_fv.png`（最初の1画面）と `sp_01.png〜` を Read で見て、文字の重なり・誤字・はみ出しを直す。`shots/` はコミットしない
- 依頼者には **FVのスクショ＋全体のスクショ数枚** を見せる。そのあと PR を出して Vercel のプレビューURL（PRのVercelコメント）も渡す。プレビューはDBにつながらないので応募フォームの送信・予約は動かない
- 余力があれば、新しいサブエージェントに経緯を渡さず `references/rubric.md`・スクショ・index.html・facts.md だけ渡して採点させ、「作り直す」と「一番損をする箇所」だけ直す

## 6. 公開（必ずPR・mainマージ＝自動で本番）
```bash
git switch -c lp/<slug>
git add lp/<slug> lps.js && git commit -m "<職種>のLP（/lp/<slug>）" && git push -u origin lp/<slug>
gh pr create --fill --draft
```
- **田中のOKをもらってから** マージ（1〜2分で本番）。手元から `vercel --prod` はしない
- 公開後：`https://hado-recruit.vercel.app/lp/<slug>` が開く／CTAでフォームが開く（テスト送信はしない）

## 7. 管理画面（https://hado-recruit.vercel.app/admin）
- 流入URL：「LP・流入URL」で広告ごとの `/r/<code>` を発行して広告に入れる
- 面談担当：設定 →「メンバーと面談担当」でLPごとの担当（代表が面談するLPは田中）
- 応募フォーム：設定 →「応募フォーム」でLPごとに項目のオン/オフ・必須・独自質問
- 依頼者に伝えるのは「URL・流入URL・担当・フォームの状態」だけ

## 8. ダメ出しを台帳に
受けたダメ出しはこのフォルダの `rules.md` に1行：`- [日付] 何をしない／何をする（理由）`。
正本は my-workspace の `hado-saiyo-lp-skill/`（田中）。メンバーの手元で受けたダメ出しは田中に伝えて正本に足してもらう。直したらコミット→ `./publish-skills.sh` で配布（入れ方：`curl -fsSL https://raw.githubusercontent.com/taiga-hado/hado-skills/main/hado-saiyo-lp-skill/install.sh | bash`）。
