# rpg_item_scene_data.py
#
# === Scene プロンプトの方針 ===
# Scene はプロンプトの末尾に置かれるので、重みなしでは Element/Rank に押し負ける。
# 種別 (:1.5) や属性 (:1.5) と渡り合うために 3 層ウェイト構造を採用:
#   (:1.4) 背景の本質宣言       ← "set on a ... display"
#   (:1.3) 視覚要素を背景固定   ← "in the background" を明示してアイテム本体に乗らないように
#   (:1.0) 補助記述             ← 雰囲気・小道具
#
# アイテムは「商品撮影調」が基本なので、シンプルなディスプレイ系を中心に揃えている。
# negative_prompt は「他シーンに化けるのを防ぐ」役割。属性とのクロス汚染も意識する
# （例: White Studio に Fire 属性が乗ったとき、AI が "outdoor volcanic landscape" 化させないよう
# `outdoor scene, lava field` を明示的に拒否）。

ITEM_SCENE_DATA = {
    "White Studio": {
        "prompt": "(isolated on a pure solid white background:1.5), (clean studio product photography lighting:1.4), plain white backdrop with no environment, centered composition, high contrast clean edges, soft even lighting, no ground, no horizon, professional product catalog presentation",
        "negative_prompt": "shadows on background, ground texture, floor, landscape, horizon, outdoors, messy, blurry background, depth of field, cave wall, stone wall, dungeon, sky, forest, lava, snow, ice, weather effects"
    },
    "Black Velvet": {
        "prompt": "(displayed on a deep black velvet background:1.5), (luxurious dark fabric backdrop with soft folds:1.4), rich black velvet surface, dramatic spotlight lighting from above, deep shadows around the edges, jewelry-store presentation, museum exhibit aesthetic, no environment beyond the velvet, centered hero composition",
        "negative_prompt": "white background, bright outdoor scene, daylight, forest, sky, dungeon stone, lava, snow, cluttered background, multiple items, busy environment, weather effects"
    },
    "Wooden Table": {
        "prompt": "(set on a weathered wooden tavern table as the surface:1.5), (rough planks of dark stained wood with visible grain in the foreground:1.4), worn wooden boards, soft warm tavern candlelight, blurred dim tavern background, scattered tankards or parchment scraps in the soft-focus background, cozy medieval inn atmosphere",
        "negative_prompt": "modern table, glass surface, plastic, sterile lab background, outdoor scene, forest, sky, dungeon stone walls, lava, snow, weather effects, multiple items in focus"
    },
    "Stone Pedestal": {
        "prompt": "(set on top of a carved stone pedestal as the display surface:1.5), (ornate gothic stone pedestal with sculpted base and weathered surface:1.4), aged grey stone column, dramatic shaft of light from above, dim atmospheric ancient hall background, swirling dust particles in the light beam, sacred reverent display atmosphere",
        "negative_prompt": "wooden table, modern display, white studio background, outdoor scene, forest, sky, lava, snow, weather effects, cluttered background, multiple items"
    },
    "Treasure Pile": {
        "prompt": "(resting on top of a pile of glittering golden treasure:1.5), (mound of gold coins, scattered gemstones and jewels filling the foreground:1.4), heaps of golden coins and trinkets surrounding the item, glittering reflections, warm dramatic spotlight from above, dim treasure vault background with stone walls, dragon-hoard atmosphere",
        "negative_prompt": "empty background, white studio, modern table, outdoor scene, forest, sky, lava, snow, weather effects, cluttered foreground item, multiple weapons in focus"
    },
    "Altar": {
        "prompt": "(set on a sacred ornate altar as the display surface:1.5), (carved stone altar with religious sigils and engravings:1.4), ancient sacred altar surface, dramatic shaft of holy light from above, dim cathedral background with stained glass windows softly glowing in the distance, swirling incense mist, reverent sacred display atmosphere",
        "negative_prompt": "modern table, kitchen, plain studio, outdoor scene, forest, sky, dungeon prison bars, lava, snow, weather effects, cluttered background, multiple items"
    }
}
