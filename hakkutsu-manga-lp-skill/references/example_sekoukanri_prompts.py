#!/usr/bin/env python3
"""ハックツ就職 for 施工管理 マンガ記事LP の画像プロンプト（Higgsfield gpt_image_2_5 / quality high / 2k）。
キャラの一貫性は chars.png（キャラシート）を image_references に渡して保つ。
usage: python3 prompts.py > prompts.json  （生成はHiggsfield MCPから投げた）"""
import json

STYLE = (
 "A full page of a Japanese SEINEN manga (gritty, cool, cinematic young-adult work drama), vertical web-advertorial page. "
 "Bold confident black ink lines, heavy blacks, screentone, dramatic lighting. Limited palette: black, white, greys, "
 "with SAFETY YELLOW (#FFE100) and GREEN (#66B72E) accents and a little orange from safety vests. NO navy, NO gold-brown sepia unless stated. "
 "CAMERA: use cinematic manga angles — extreme ultra-wide fisheye LOW ANGLES, high top-down shots, extreme close-ups, foreshortened hands thrust at the viewer. "
 "PAGE LAYOUT — critical: panels cut by clean black borders with thin white gutters, but they must NOT be equal rectangles in a grid. "
 "Cut it like a real manga page: SLANTED diagonal borders, wedge and trapezoid panels, clearly different panel sizes, one big dominant panel, "
 "panels overlapping, and characters' heads, hands, helmets BREAKING OUT over panel borders. Bleed to the page edges, no outer margin. "
 "EXPRESSIONS BIG AND VARIED, never neutral: blue vertical despair lines, jaw drops, sweat drops, starry eyes, smug grins, comedic chibi (SD) reactions where stated. "
 "White speech bubbles with black outlines and VERTICAL Japanese text; jagged burst bubbles for shouts, small wobbly bubbles for muttering."
)
YUTO = ("YUTO (same as the reference sheet): Japanese man, 23, slim, messy black mop hair over his forehead, slightly droopy eyes, grey hoodie.")
REN = ("REN (same as the reference sheet): Japanese man, 26, tall, tanned, two-block short hair, sharp confident eyes. "
       "At work: white hard hat, orange-yellow reflective safety vest over dark work jacket. Off duty: black T-shirt and denim.")
RULES = ("Render ONLY the Japanese texts listed, spelled exactly, every character perfectly formed and legible; no bubble left empty. "
         "Do NOT add any other text, caption, sign, logo, watermark, page number or English.")

def P(body): return f"{STYLE}\n{YUTO}\n{REN}\n{body}\n{RULES}"

PAGES = {
"fv": ("A cinematic advertising poster, Japanese seinen manga illustration rendered with photographic grit, vertical. "
 f"{REN} At night on a rain-wet construction site that reflects floodlights, REN crouches low and thrusts a tablet showing building blueprints "
 "straight toward the camera, extreme ultra-wide fisheye LOW ANGLE, the tablet and his hand huge in the foreground, his face looking down at the viewer with a cool confident half-smile. "
 "Behind him: steel frames, a tall tower crane with lights, a night sky. Black, white, grey with safety-yellow and orange accents, strong contrast. "
 "Typography (huge, heavy, pure white, extra-bold Japanese gothic, VERTICAL): on the RIGHT edge top-to-bottom: 施工管理 . On the LEFT side lower: って、ダサい？ . "
 "Below that on the left, three small white bold horizontal lines: 未経験OK / 年収500万円以上 / 土日休み . "
 "At the bottom center a small white pill: ↓ マンガで読む . Leave the top 12% calm and dark for a logo. " + RULES),

"p1": P("""3 panels.
PANEL 1 (tall vertical panel taking the whole RIGHT half, top to bottom): a high TOP-DOWN shot of a huge dim warehouse at midnight; tiny YUTO alone in his grey hoodie (NO hard hat, NO safety vest) carrying a cardboard box between endless shelves. Lonely. Bubble: 今日も、箱を運んで終わった
PANEL 2 (top LEFT, slanted bottom border): close-up of YUTO's face lit by his phone, blue vertical despair lines; the phone screen shows stacked chat notifications. Texts inside the phone as chat bubbles: 家買った ／ 車納車した ／ 結婚します！ . Small wobbly bubble: …みんな、いつの間に…
PANEL 3 (bottom LEFT, wedge-shaped): YUTO's hand holding a pay slip, the slip shows: 差引支給額 168,000 . Thought bubble: このまま10年経ったら、俺…"""),

"p2": P("""3 panels.
PANEL 1 (wide and short across the top): night street, YUTO walks past a construction site fence with floodlight glow, hood up. A voice bubble from off-panel behind him: …ユウトか？
PANEL 2 (the dominant panel, about 60% of the page, REN's helmet and raised hand BREAK OUT over the borders): REN in work gear stands backlit by a floodlight, seen from an extreme LOW ANGLE, lifting the brim of his white hard hat with two fingers, cool grin. Tower crane behind. Huge white vertical impact lettering on the side: 施工管理 3年目 . Bubble from REN: やっぱユウトだ。久しぶり
PANEL 3 (small slanted panel bottom): YUTO with dot eyes, stunned, pointing. Bubble from YUTO: レン先輩!? え、この現場の人…？  Small bubble from REN: ここ、俺が回してる"""),

"p3": P("""4 panels, comedy page.
PANEL 1 (wide top): a lively izakaya, YUTO and REN (off-duty, black T-shirt) clink beer mugs. Bubble from YUTO: でも施工管理ってさ…
PANEL 2 (big central panel with a JAGGED spiky border, rendered in black-and-white only, it is YUTO's imagination): a comedic hell: a screaming foreman with veins, an office at 2 AM with a sleeping bag, a calendar with every day marked work; a CHIBI (SD) crying YUTO running away. Impact lettering scattered: 怒号  徹夜  休みゼロ . Jagged burst bubble from YUTO: ブラックの代名詞じゃん!!
PANEL 3 (small inset): REN calmly eating edamame, deadpan straight face. Bubble: うん。だいたい合ってる
PANEL 4 (slanted bottom panel): YUTO falls backward off his chair in classic manga pratfall, legs in the air. Impact lettering: ズコッ  Bubble: 否定しないんかい!!"""),

"p4": P("""IMPORTANT: this whole page takes place in the izakaya at night and REN is OFF DUTY: black T-shirt, NO hard hat, NO safety vest (except inside the flashback panel). 3 panels.
PANEL 1 (small top): REN sets down his mug, serious face, izakaya. Bubble: 正直、施工管理の会社はキツいとこが多い。俺の1社目もそうだった
PANEL 2 (large trapezoid flashback panel, desaturated GREYSCALE with heavy screentone and rough edges): younger REN asleep at a cluttered site-office desk after midnight, still gripping a ruler, piles of drawings; wall clock shows 2:00. Narration box (vertical): 土日も現場。求人票の「残業少なめ」ってなんだったんだよ
PANEL 3 (small bottom, back in color): YUTO leaning in. Bubble from YUTO: …じゃあなんで辞めなかったんすか？  Bubble from REN, small smile: 仕事自体は、好きだったから"""),

"p5": P("""3 panels, the hero page.
PANEL 1 (three thin slanted strips across the top, like a time-lapse): an empty lot -> steel frame with cranes -> a finished modern apartment tower. Narration boxes: 何もない土地が、何百人の手で建物になる ／ その段取りを全部握ってるのが、施工管理
PANEL 2 (dominant bleed panel, ~70% of the page): dawn on the rooftop of a nearly finished high-rise; REN in hard hat and vest seen from behind and slightly below with an extreme ultra-wide lens, the whole city spreading below, sunrise flaring on his helmet. Huge pure-white extra-bold VERTICAL lettering on the right: 地図に残る仕事 . Bubble from REN: 完成した日の景色は、何回見ても鳥肌立つ
PANEL 3 (small panel biting into the lower-left corner of panel 2): back in the izakaya, YUTO with sparkling starry eyes, mouth open. Small bubble: …かっけぇ…"""),

"p6": P("""IMPORTANT: this whole page takes place in the izakaya at night and REN is OFF DUTY: black T-shirt, NO hard hat, NO safety vest (except inside the flashback panel). 3 panels, money reveal.
PANEL 1 (small top): YUTO whispering, sweat drop. Bubble: で、先輩…給料って…？  REN (black T-shirt) silently holds out his phone across the izakaya table.
PANEL 2 (big diagonal panel): extreme close-up of the phone screen showing: 年収 5,200,000円 . YUTO's face BURSTS out over the panel border, jaw dropped to the floor, eyes popping. LARGE red impact lettering outlined in white: 俺の倍だが!?
PANEL 3 (wide bottom): REN in his black T-shirt at the izakaya table explaining with a confident grin, beer mug in hand; behind him a stylized green upward arrow over simple building silhouettes as a graphic backdrop. Bubble upper: 建設業界はずっと人手不足。だから未経験からでも給料の水準が高いんだ  Bubble lower: 資格を取れば、もっと上がる"""),

"p7": P("""IMPORTANT: this whole page takes place in the izakaya at night and REN is OFF DUTY: black T-shirt, NO hard hat, NO safety vest (except inside the flashback panel). 3 panels, the key page.
PANEL 1 (small top): YUTO suddenly calm and suspicious, half-lidded eyes. Bubble: …でも、ブラックなんでしょ？  REN raises one index finger. Bubble: そこなんだよ
PANEL 2 (dominant central panel, graphic and symbolic): a row of TEN construction hard hats on a dark background: nine are grey, cracked and in shadow; ONE glows bright safety-yellow with a radiant light. Huge white bold lettering: 約1割 . Bubble from REN: 給料も休みもちゃんとしてる会社は、俺の感覚だと全体の1割くらい  Second bubble: 今の会社は土日休みで、残業も月数時間
PANEL 3 (slanted bottom panel): YUTO stands up and clenches his fist, fired up, motion lines. Jagged bubble: その1割に入れば勝ちじゃん!!"""),

"p8": P("""3 panels, comedy page.
PANEL 1 (wide top): night walk home, YUTO grinning, typing on his phone, fired up. Bubble: よーし、ホワイトな1割を探すぞ！
PANEL 2 (tall dominant panel): the phone screen exploding outward into an endless scrolling wall of identical job listings, all with the same smiling group photo, tags: アットホーム  未経験歓迎  残業少なめ . YUTO's eyes are comedic spirals, sweat flying. Wobbly bubble: 全部…ホワイトに見える…
PANEL 3 (small bottom-right inset): a phone chat screen with a message from REN: だろ？求人票じゃ分かんないんだよ。俺も1社目はそれで外した"""),

"p9": P("""3 panels, finale.
PANEL 1 (small top): the chat continues on the phone screen, messages from REN: 俺は2社目、ハックツ就職 for 施工管理に相談して決めた ／ 現場の中身まで知ってる人が、その1割を紹介してくれる ／ タダだし、LINEで聞くだけでもいいぞ
PANEL 2 (slanted small panel): extreme close-up of YUTO's thumb pressing a green add-friend button on the phone. Impact lettering: ポチッ
PANEL 3 (big bleed panel, bottom half, mirror of the poster): FUTURE YUTO — clearly YUTO, not REN: his messy black mop hair sticking out under the helmet, lighter skin, slimmer build, droopy-but-now-determined eyes — in white hard hat and orange-yellow safety vest standing on a floodlit night construction site, extreme LOW ANGLE, confident look, tower crane behind. Huge pure-white extra-bold VERTICAL lettering: 俺も、そっち側へ。"""),
}

if __name__ == "__main__":
    print(json.dumps(PAGES, ensure_ascii=False, indent=1))
