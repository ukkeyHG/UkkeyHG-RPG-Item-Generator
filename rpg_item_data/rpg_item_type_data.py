# rpg_item_type_data.py
#
# === category フィールドについて ===
# 各アイテムに category を付与し、Rank プロンプト（Epic/Legendary 等）が
# カテゴリに応じた表現を選べるようにする。
#
# カテゴリ一覧（11種、機能別グルーピング）:
#   weapon_blade        - 刃物武器 (Sword / Greatsword / Dagger)
#   weapon_axe          - 斧 (Axe)
#   weapon_blunt        - 鈍器 (Mace / Warhammer)
#   weapon_polearm      - 長柄武器 (Spear / Halberd)
#   weapon_ranged       - 飛び道具 (Bow / Crossbow)
#   weapon_magic        - 魔法武器 (Staff / Wand)
#   shield              - 盾 (Shield / Tower Shield)
#   armor_head          - 頭防具 (Helmet)
#   armor_body          - 胴防具 (Plate Armor / Chain Mail / Robe)
#   armor_hands         - 手防具 (Gauntlets)
#   armor_feet          - 足防具 (Boots)
#
# 新アイテム追加時は適切なカテゴリを必ず指定すること。
# Rank データ側で category に応じた個別プロンプトを定義している。
#
# === プロンプトの方針 ===
# アイテム単体を画面中央に配置する「商品撮影調」が基本。
# 種族プロンプトと違い「ポーズ」「戦闘姿勢」は不要。代わりに
#   - アイテムの解剖学（刃の形状・柄・装飾部位）
#   - 設置・配置（横置き / 立てかけ / 浮遊 / 置かれている）
#   - 視点（正面 / 三分の一 / 真上から）
# を中心に記述する。装備のグレードや属性エフェクトは Rank / Element 側に任せる。

ITEM_TYPE_DATA = {
    # ==================== WEAPON: BLADE ====================
    "Sword": {
        "category": "weapon_blade",
        "prompt": "(a single one-handed straight steel sword, classic medieval arming sword:1.5), (full weapon visible from pommel to blade tip, entire weapon shown in frame:1.4), straight double-edged steel blade with a sharp pointed tip, central fuller groove running down the blade, simple cross-guard quillons, leather-wrapped handle grip, round metal pommel, {laid horizontally on the surface|placed diagonally across the surface|standing upright with the tip pointing down|displayed at a slight angle}, {three-quarter view|side profile view|front-facing display angle}, polished steel finish reflecting light, single subject the sword alone",
        "negative_prompt": "two-handed greatsword, curved scimitar, katana, dagger, knife, broken sword, shattered blade, multiple swords, sword pile, weapon rack, person holding the sword, hand gripping, character, warrior, soldier, sheath, scabbard, axe, mace, hammer, spear, bow, staff, wand, shield, armor, helmet, gauntlet, boots"
    },
    "Greatsword": {
        "category": "weapon_blade",
        "prompt": "(a massive two-handed greatsword, huge medieval claymore-style blade:1.5), (full weapon visible from pommel to tip, entire towering weapon shown in frame:1.4), enormously long double-edged steel blade, wide blade width, prominent central fuller, long extended ricasso below the cross-guard, oversized cross-guard with downturned quillons, long leather-wrapped two-handed grip, heavy round counterweight pommel, {standing upright tip-down planted on the ground|leaned diagonally against the surface|laid horizontally across the entire frame|displayed standing on its pommel}, {three-quarter view|side profile view|imposing low-angle view}, polished gleaming steel finish, single subject the greatsword alone",
        "negative_prompt": "one-handed sword, dagger, knife, short sword, curved blade, katana, scimitar, broken weapon, multiple weapons, weapon rack, person, character, warrior, hand gripping, sheath, axe, mace, hammer, spear, bow, staff, wand, shield, armor"
    },
    "Dagger": {
        "category": "weapon_blade",
        "prompt": "(a small one-handed dagger, short medieval blade weapon:1.5), (full dagger visible from pommel to blade tip, entire weapon shown in frame:1.4), short pointed double-edged steel blade with sharp tip, narrow blade profile, small cross-guard, leather-wrapped grip handle, small round pommel, {laid horizontally on the surface|placed diagonally across the surface|standing upright tip-down|displayed at a dramatic angle}, {three-quarter close-up view|side profile view|front-facing angle}, polished steel finish, single subject the dagger alone",
        "negative_prompt": "long sword, greatsword, two-handed weapon, sword, axe, kitchen knife, modern knife, multiple daggers, knife pile, person holding, hand gripping, sheath, scabbard, mace, hammer, spear, bow, staff, wand, shield, armor"
    },

    # ==================== WEAPON: AXE ====================
    "Axe": {
        "category": "weapon_axe",
        "prompt": "(a single one-handed battle axe, medieval war axe:1.5), (full weapon visible from haft to axe head, entire weapon shown in frame:1.4), single curved steel axe head with sharp cutting edge, sturdy wooden haft wrapped with leather grip, small spike or hammer poll opposite the cutting edge, metal cap on the haft butt, {laid horizontally on the surface|placed diagonally with the head down|standing upright leaned against something|displayed at a slight angle}, {three-quarter view|side profile view showing the axe head|front-facing display angle}, polished steel head reflecting light, weathered wooden haft, single subject the axe alone",
        "negative_prompt": "modern axe, lumber axe, fire axe, two-handed greataxe, double-bladed axe, multiple axes, broken haft, person holding, hand gripping, character, woodcutter, sword, mace, hammer, spear, bow, staff, wand, shield, armor"
    },

    # ==================== WEAPON: BLUNT ====================
    "Mace": {
        "category": "weapon_blunt",
        "prompt": "(a single one-handed flanged mace, medieval blunt weapon:1.5), (full weapon visible from grip to mace head, entire weapon shown in frame:1.4), heavy flanged steel mace head with vertical metal flanges arrayed around the head, sturdy steel-banded shaft, leather-wrapped grip handle, small pommel cap, {laid horizontally on the surface|placed diagonally with the head resting down|standing upright on its pommel|displayed at a slight angle}, {three-quarter view|side profile showing the flanged head|front-facing angle}, polished steel head, single subject the mace alone",
        "negative_prompt": "warhammer, spiked club, modern weapon, multiple maces, person holding, hand gripping, character, sword, axe, hammer, spear, bow, staff, wand, shield, armor"
    },
    "Warhammer": {
        "category": "weapon_blunt",
        "prompt": "(a massive two-handed warhammer, huge medieval blunt weapon:1.5), (full weapon visible from grip to hammer head, entire towering weapon shown in frame:1.4), heavy rectangular steel hammer head with a flat striking face on one side and a curved spike or beak on the other, long sturdy wooden shaft reinforced with iron bands, leather-wrapped two-handed grip, metal end cap, {standing upright head-down planted on the ground|leaned diagonally against the surface|laid horizontally across the frame|displayed at an imposing angle}, {three-quarter view|side profile showing the hammer head|imposing low-angle view}, polished steel hammer head, weathered wooden shaft, single subject the warhammer alone",
        "negative_prompt": "one-handed mace, light hammer, modern hammer, smith hammer, multiple hammers, person holding, hand gripping, character, sword, axe, mace, spear, bow, staff, wand, shield, armor"
    },

    # ==================== WEAPON: POLEARM ====================
    "Spear": {
        "category": "weapon_polearm",
        "prompt": "(a long polearm spear, medieval thrusting weapon:1.5), (full weapon visible from butt to spear point, entire long weapon shown in frame:1.4), narrow leaf-shaped or diamond-shaped steel spear tip with sharp point, long straight wooden shaft, simple metal collar at the base of the tip, leather-wrapped grip section in the middle, metal end cap on the butt, {laid horizontally across the entire frame|placed diagonally tip-up|standing upright leaned against something|displayed at a steep angle}, {three-quarter view|side profile view|low-angle view emphasizing length}, polished steel tip, weathered wooden shaft, single subject the spear alone",
        "negative_prompt": "halberd, glaive, axe-blade tip, javelin, harpoon, modern spear, multiple spears, person holding, hand gripping, character, soldier, sword, axe, mace, hammer, bow, staff, wand, shield, armor"
    },
    "Halberd": {
        "category": "weapon_polearm",
        "prompt": "(a long polearm halberd, medieval combination weapon:1.5), (full weapon visible from butt to top spike, entire towering weapon shown in frame:1.4), large curved steel axe blade on one side of the head, opposing curved spike or hook, sharp top spike rising from the head, long sturdy wooden shaft, metal langets reinforcing the head mount, leather-wrapped grip section, metal end cap, {standing upright head-up planted on the ground|leaned diagonally against the surface|laid horizontally across the entire frame|displayed at an imposing angle}, {three-quarter view showing the elaborate head|side profile view|imposing low-angle view}, polished steel head pieces, weathered wooden shaft, single subject the halberd alone",
        "negative_prompt": "simple spear, glaive, naginata, modern polearm, multiple weapons, person holding, hand gripping, character, soldier, guard, sword, axe, mace, hammer, bow, staff, wand, shield, armor"
    },

    # ==================== WEAPON: RANGED ====================
    "Bow": {
        "category": "weapon_ranged",
        "prompt": "(a single medieval longbow, classic wooden archery bow:1.5), (full weapon visible from upper tip to lower tip, entire bow shown in frame:1.4), curved wooden bow limbs forming a graceful arc, taut bowstring stretched between the two tips, leather-wrapped grip in the center of the bow, decorative carved horn nocks at the tips, {standing upright leaned against the surface|laid diagonally across the frame|displayed at a slight angle showing the curve|placed flat with the string visible}, {three-quarter view|side profile showing the curve|front-facing angle}, polished smooth wooden finish, taut tensioned bowstring, single subject the bow alone",
        "negative_prompt": "crossbow, modern compound bow, recurve bow with sights, shortbow, broken bow, snapped string, multiple bows, person holding, hand gripping, archer, arrow nocked, quiver of arrows, sword, axe, mace, hammer, spear, staff, wand, shield, armor"
    },
    "Crossbow": {
        "category": "weapon_ranged",
        "prompt": "(a single medieval crossbow, classic wooden ranged weapon:1.5), (full weapon visible with stock and bow limbs, entire crossbow shown in frame:1.4), wooden stock body with a trigger mechanism near the rear, short stiff bow limbs mounted at the front of the stock, taut bowstring drawn across the limbs, simple iron stirrup at the very front for foot-loading, polished wooden finish, iron fittings reinforcing the stock, {laid horizontally on the surface|placed diagonally pointing forward|displayed angled showing the trigger and stock|propped up on its stirrup}, {three-quarter view|side profile view|front-facing angle showing the bow}, polished steel mechanism, weathered wooden stock, single subject the crossbow alone",
        "negative_prompt": "modern compound crossbow, hunting crossbow with scope, simple longbow, recurve bow, broken crossbow, multiple crossbows, person holding, hand gripping, character, soldier, bolts loaded, quiver, sword, axe, mace, hammer, spear, staff, wand, shield, armor"
    },

    # ==================== WEAPON: MAGIC ====================
    "Staff": {
        "category": "weapon_magic",
        "prompt": "(a tall two-handed wizard staff, magical mage focus weapon:1.5), (full weapon visible from butt to top, entire towering staff shown in frame:1.4), long sturdy wooden staff shaft, ornate top with a mounted gemstone or crystal as the focus, twisted carved wood near the top forming a natural setting for the gem, leather-wrapped grip section in the middle, metal end cap on the butt, {standing upright planted on the ground|leaned diagonally against the surface|laid horizontally across the entire frame|displayed at a slight imposing angle}, {three-quarter view emphasizing the gem top|side profile view|low-angle view emphasizing height}, faint magical glow emanating from the focus gem, weathered carved wooden shaft, single subject the staff alone",
        "negative_prompt": "modern walking stick, wizard cane, scepter, simple stick, broken staff, no gem on top, multiple staves, person holding, hand gripping, wizard, mage, character, sword, axe, mace, hammer, spear, bow, wand, shield, armor"
    },
    "Wand": {
        "category": "weapon_magic",
        "prompt": "(a small one-handed magic wand, short magical focus weapon:1.5), (full weapon visible from grip to tip, entire wand shown in frame:1.4), slender carved wooden or metal wand body, ornate tip with a small mounted gemstone or crystal as the focus, decorative carved or twisted spiraling pattern along the body, leather-wrapped or polished grip handle, small decorative pommel cap on the butt, {laid horizontally on the surface|placed diagonally|standing upright tip-up|displayed at a slight angle}, {three-quarter close-up view|side profile|front-facing angle}, faint magical glow emanating from the focus gem at the tip, polished or carved finish, single subject the wand alone",
        "negative_prompt": "long staff, scepter, conductor baton, broken wand, no gem at the tip, multiple wands, person holding, hand gripping, wizard, mage, character, sword, axe, mace, hammer, spear, bow, staff, shield, armor"
    },

    # ==================== SHIELD ====================
    "Shield": {
        "category": "shield",
        "prompt": "(a single medieval round shield or kite shield, classic warrior's defensive shield:1.5), (full shield visible from edge to edge, entire shield face shown in frame:1.4), {round wooden shield with iron rim and central iron boss|kite-shaped wooden shield with iron-banded edges|heater-style shield with a heraldic blank field}, sturdy reinforced rim, central metal boss or sigil, leather strap visible on the back edge, weathered wood-and-iron construction, {standing upright facing the camera|leaned diagonally against the surface|laid flat showing the front face|displayed at a slight angle}, {three-quarter view|front-facing angle showing the entire face|side profile showing thickness}, polished metal fittings, weathered wooden surface, single subject the shield alone",
        "negative_prompt": "tower shield, massive shield, riot shield, modern shield, broken shield, splintered, multiple shields, shield wall, person holding, hand gripping, character, warrior, soldier, weapon, sword, axe, helmet, armor"
    },
    "Tower Shield": {
        "category": "shield",
        "prompt": "(a massive tall tower shield, oversized full-body defensive shield:1.5), (full shield visible from top to ground, entire towering shield face shown in frame:1.4), tall rectangular shield body taller than a person, sturdy iron-reinforced edges all around, prominent central iron boss or heraldic sigil, vertical iron bands running down the face, weathered wood-and-iron construction, {standing upright planted on the ground|leaned diagonally against the surface|displayed at an imposing low angle|laid flat showing the entire face}, {three-quarter view|imposing low-angle view|front-facing angle showing the entire face}, polished metal fittings reflecting light, weathered wooden surface, single subject the tower shield alone",
        "negative_prompt": "small round shield, buckler, kite shield, modern riot shield, broken shield, multiple shields, shield wall, person holding, hand gripping, warrior, soldier, weapon, sword, helmet, armor"
    },

    # ==================== ARMOR: HEAD ====================
    "Helmet": {
        "category": "armor_head",
        "prompt": "(a single medieval steel helmet, classic warrior's head armor:1.5), (full helmet visible from crown to bottom edge, entire helmet shown in frame:1.4), {great helm with narrow eye slit|barbute with a T-shaped face opening|sallet helm with a visor|kettle hat with a wide brim|bascinet with a pointed crown}, polished steel construction, riveted seams, leather chin strap visible, internal padding glimpsed at the bottom edge, {placed upright on the surface as if displayed on a stand|laid on its side showing the profile|displayed at a slight angle|sitting on the ground}, {three-quarter view|front-facing angle showing the face opening|side profile showing the silhouette}, polished steel finish reflecting light, no person inside the helmet, hollow helmet on display, single subject the helmet alone",
        "negative_prompt": "modern helmet, motorcycle helmet, military helmet, hard hat, person wearing, character, soldier, knight head, decapitated head inside, complete armor set, multiple helmets, sword, shield, body armor, gauntlet, boots"
    },

    # ==================== ARMOR: BODY ====================
    "Plate Armor": {
        "category": "armor_body",
        "prompt": "(a single medieval steel plate breastplate cuirass, classic heavy body armor:1.5), (full breastplate visible from shoulders to waist, entire body armor piece shown in frame:1.4), polished steel chest and back plate, riveted shoulder pauldrons attached, articulated lower fauld plates protecting the waist, leather straps and buckles visible on the sides, internal padding glimpsed at the edges, {displayed upright on a wooden armor stand|laid flat showing the entire chest|placed at a slight angle showing the volume|standing as if worn but no person inside}, {three-quarter view|front-facing angle showing the chest|side profile showing the shape}, polished steel finish reflecting light, no person inside the armor, hollow empty armor on display, single subject the breastplate alone",
        "negative_prompt": "chain mail, leather armor, robe, modern body armor, kevlar vest, person wearing, character, soldier, knight, decapitated body, head visible, multiple armor sets, complete suit of armor with helmet and limbs, sword, shield, helmet, gauntlet, boots"
    },
    "Chain Mail": {
        "category": "armor_body",
        "prompt": "(a single medieval chain mail hauberk, classic medium body armor of interlocked metal rings:1.5), (full hauberk visible from shoulders to hips, entire body armor piece shown in frame:1.4), tightly woven interlocking iron rings forming a flexible mesh shirt, short sleeves at the shoulders, hem extending past the waist, leather lacing at the neck opening, slight drape and weight visible in the mesh, riveted ring construction visible up close, {displayed upright on a wooden armor stand|laid flat showing the entire mesh|hanging from a hook showing the drape|displayed at a slight angle showing the volume}, {three-quarter view|front-facing angle showing the chest|side profile showing the drape}, weathered iron ring finish, no person inside, hollow empty hauberk on display, single subject the chain mail alone",
        "negative_prompt": "plate armor, solid breastplate, leather armor, modern armor, person wearing, character, knight, soldier, head visible, body inside, multiple armor sets, complete suit, sword, shield, helmet, gauntlet, boots"
    },
    "Robe": {
        "category": "armor_body",
        "prompt": "(a single mage robe, classic light fabric magical garment:1.5), (full robe visible from shoulders to hem, entire flowing garment shown in frame:1.4), long flowing fabric robe with wide sleeves, ornate embroidered hem and cuffs with arcane symbols, hooded neckline, fabric sash or cord belt around the waist, deep folds and drape in the heavy cloth, decorative trim along the edges, {displayed upright on a wooden mannequin stand|laid flat showing the entire layout|hanging from a hook showing the drape|spread out showing the embroidery}, {three-quarter view|front-facing angle showing the chest and embroidery|side profile showing the drape}, rich fabric texture, no person inside, hollow empty robe on display, single subject the robe alone",
        "negative_prompt": "plate armor, chain mail, modern coat, jacket, person wearing, mage, wizard, character, head visible, body inside, multiple robes, sword, shield, helmet, gauntlet, boots"
    },

    # ==================== ARMOR: HANDS ====================
    "Gauntlets": {
        "category": "armor_hands",
        "prompt": "(a pair of medieval steel gauntlets, classic plate hand armor:1.5), (both gauntlets visible from cuff to fingertips, entire pair shown in frame:1.4), polished steel articulated finger plates, segmented knuckle plates, sturdy back-of-hand plate, flared cuff covering the wrist, leather palm padding visible, internal padding glimpsed at the cuff opening, {pair displayed side by side on the surface|crossed in an X shape|one upright and one laid flat|displayed mirroring each other}, {three-quarter view|front-facing angle showing the back of the hands|side profile showing the cuff}, polished steel finish reflecting light, no hands inside the gauntlets, hollow empty gauntlets on display, paired gauntlets as a single subject",
        "negative_prompt": "single gauntlet only, modern gloves, leather gloves, work gloves, person wearing, hand inside, fingers visible flesh, character, knight, complete suit of armor, multiple pairs, sword, shield, helmet, body armor, boots"
    },

    # ==================== ARMOR: FEET ====================
    "Boots": {
        "category": "armor_feet",
        "prompt": "(a pair of medieval boots, classic warrior's footwear:1.5), (both boots visible from sole to top opening, entire pair shown in frame:1.4), {leather boots with iron buckles and reinforced toe caps|steel sabatons with articulated plates|tall riding boots with straps and decorative trim|sturdy travel boots with thick soles}, weathered leather or polished steel finish depending on type, internal padding glimpsed at the top opening, sturdy thick soles, decorative buckles or laces, {pair displayed side by side standing upright|one tipped over and one upright|placed at a slight angle|displayed as if just removed}, {three-quarter view|front-facing angle showing the toes|side profile showing the silhouette}, polished or weathered finish, no feet inside, hollow empty boots on display, paired boots as a single subject",
        "negative_prompt": "single boot only, modern boots, sneakers, military boots, hiking boots, person wearing, foot inside, leg visible, character, complete suit of armor, multiple pairs, sword, shield, helmet, body armor, gauntlet"
    },
}
