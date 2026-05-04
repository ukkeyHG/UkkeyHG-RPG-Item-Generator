# rpg_item_element_data.py
#
# === prompt の方針（最重要） ===
# 属性は「アイテム本体の材質・表面に乗っているもの」 + 「アイテム全体（金属・木・布の表面）の色を属性色に塗り替える」
# の2層を最強ウェイトで主張する。何もしないと AI はアイテムのデフォルト色（剣=銀、木=茶色 等）
# を優先し、目立つ部位（刃先など）だけ部分塗布で済ませてしまう。
#
# 4 層ウェイト構造:
#   (:1.5) 全表面（金属/木/布/革）の色塗り替え     ← "metal, wood, leather and fabric surfaces deeply colored ..."
#   (:1.5) アイテム本体への完全エフェクト被覆       ← "item completely engulfed/wrapped in ..."
#   (:1.4) 全体の染色詳細
#   (:1.3) 表面エフェクト
#   (:1.0) 補助記述                                ← グロー・霧・粒子など
#
# 環境記述（"surroundings filled with..." / "surrounded by..."）は使わない。
# 周囲記述は AI が属性を背景に逃がす原因になる（例: 炎の浮く床、霧立ち込めた背景）。
# 動詞は「wrapped/covering/engulfed/blanket/every inch」など本体を完全包囲する語を使う。
#
# === negative_prompt の方針 ===
# 汎用的な色名/材質名（red, blue, green 等）はシーンや種別のポジティブを
# 打ち消してしまうので使わない。「対義属性のエフェクトがアイテム本体に乗ると
# おかしいもの」を narrow に列挙する（例: Fire なら "icicles, frost coating"）。

ITEM_ELEMENT_DATA = {
    "None": {
        "prompt": "",
        "negative_prompt": ""
    },
    "Fire": {
        "prompt": "(item's metal, wood, leather and fabric surfaces deeply colored crimson red with ember orange accents:1.5), (visible burning crimson flames erupting from the item, prominent flame tongues licking and covering the item, entire weapon or armor wreathed in raging fire on the item only:1.5), (every surface of the item tinted with fiery red and ember orange:1.4), glowing red-hot accents with molten cracks across the surface, flickering flame tongues rising from the item, smoldering crimson glow on the metal and wood, heat haze rising from the item itself, embers floating just above the item's surface",
        "negative_prompt": "icicles, frost coating, ice crystals, freezing aura, natural unmodified metal color, plain steel, fire on the ground, fire on the floor, flames burning from the table, flames spreading from the item to the surroundings, fire trails on the floor, outdoor volcanic landscape, lava field, burning forest, scene replaced by lava environment"
    },
    "Ice": {
        "prompt": "(item's metal, wood, leather and fabric surfaces deeply colored pale ice blue and frosty white:1.5), (the item completely encrusted with thick crystalline frost coating on the item surface only:1.5), (every surface of the item deeply tinted icy pale blue and white with visible frost patterns:1.4), frozen blue glow across the metal and wood, thick crystalline frost coating the entire item, frost crystals forming along the edges, frozen aura clinging tightly to the item, ice crystals forming on the surface, faint cold mist rising just from the item itself",
        "negative_prompt": "flames on item, scorched surface, smoldering embers, lava on item, plain warm metal tone, ice crystals on the ground, ice spikes growing from the floor, frost patches on the floor around the item, ice formations on the surroundings, ice growths spreading from the item to the floor, ice tendrils, ice vines, frost vines on the surroundings, outdoor snowy landscape, snowy village, blizzard, frozen lake outdoors, falling snow, scene replaced by snowy environment"
    },
    "Poison": {
        "prompt": "(item's metal, wood, leather and fabric surfaces deeply colored sickly green and necrotic purple:1.5), (the item completely oozing and dripping with toxic sludge on the item surface only:1.5), (every surface of the item deeply tinted toxic green and bruised purple:1.4), sickly neon green glow across the metal and wood, necrotic purple veins visible on the surface, dripping poison from the item only, toxic mist clinging tightly to the item, viscous green ooze coating the edges",
        "negative_prompt": "holy radiance, divine purification, sterile blessed aura, healthy clean polished surface, poison puddles on the ground, toxic spills on the floor, poison clouds covering the floor, outdoor toxic swamp, poison forest landscape, scene replaced by swamp"
    },
    "Lightning": {
        "prompt": "(item's metal, wood, leather and fabric surfaces deeply colored electric blue and crackling cyan:1.5), (the item completely covered in arcing electric currents on the item surface only:1.5), (every surface of the item deeply tinted vivid electric blue and crackling cyan:1.4), cyan lightning streaks across the metal, sparks emitting from the item only, glowing blue veins of lightning on the item, electrified aura clinging tightly to the form, crackling arcs jumping along the edges of the item",
        "negative_prompt": "flame burst on item, watery surface, calm matte unmodified finish, plain metal color, sparks scattered on the floor, lightning bolts on the ground, electrical arcs on the floor around the item, lightning patterns on the surroundings, outdoor stormy sky, lightning strikes filling the sky, outdoor thunderstorm landscape, scene replaced by stormy environment"
    },
    "Dark": {
        "prompt": "(item's metal, wood, leather and fabric surfaces deeply colored pitch black and absolute void darkness:1.5), (the item completely wrapped in shadowy jet black aura on the item surface only:1.5), (every surface of the item deeply tinted absolute pitch black and deep shadow:1.4), dark mist clinging tightly to the surface, swirling jet black void energy on the item only, abyssal silhouette, faint glowing dark purple highlights only at the edges, shadow tendrils emanating from the item only, deep shadow at the rim of the item",
        "negative_prompt": "holy halo, divine angelic aura, shining sun rays on item, bright unmodified metal, vivid bright purple body color, neon purple surface, magenta hue dominating, shadow puddles on the floor, dark patches on the ground around the item, void cracks on the floor, outdoor void abyss landscape, abyssal cosmic background, scene replaced by void environment"
    },
    "Light": {
        "prompt": "(item's metal, wood, leather and fabric surfaces deeply colored radiant gold and pearlescent white:1.5), (the item completely radiating golden divine light on the item surface only:1.5), (every surface of the item deeply tinted shining golden and luminous white:1.4), glowing white highlights on the metal, halo of holy light around the item only, celestial luminescence emanating from the surface, sacred glow on the form, faint gold particles drifting just above the item",
        "negative_prompt": "demonic shadow tendrils, void corruption marks, abyssal mist on item, dull dark unmodified metal, light spots on the floor, glowing patches on the ground around the item, light beams on the floor, outdoor heavenly cloud landscape, divine sky outdoors, scene replaced by celestial heaven, bright sky background"
    },
    "Metal": {
        "prompt": "(item entirely composed of solid polished chrome silver metal, no wood visible, no leather visible, no fabric visible, completely metallic construction even on parts that would normally be other materials:1.6), (the item fully covered in shiny burnished steel and iron plating fused to the form, even the grip and handle become metal:1.5), (every surface of the item replaced with reflective metallic plating with rivets and steel armor segments:1.4), mirror-like reflective chrome surface, polished steel sheen on the entire item, cold hardened iron texture covering the item, hammered metal plating with visible seams and rivets, statue-like solid metal form, brushed steel highlights",
        "negative_prompt": "cloth fabric grip, leather wrapping, paper texture, wooden handle, organic surface, metal shards on the floor, metallic scraps on the ground, metal plating on the floor around the item, industrial factory background, sci-fi metal environment, scene replaced by metallic facility"
    }
}
