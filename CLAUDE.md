# CLAUDE.md

このファイルは Claude Code がこのリポジトリで作業する際のガイドです。

## プロジェクト概要

ComfyUI 用のカスタムノード `RPG Item Generator`。
ユーザーが選択した「スタイル / アイテム種別 / 属性 / ランク / シーン」から、ダークファンタジー RPG 向けのポジティブ／ネガティブプロンプトを合成し、CLIP エンコード結果と KSampler 推奨値（steps / cfg / sampler / scheduler）も併せて出力する。

姉妹プロジェクトに [UkkeyHG-RPG-Monster-Generator](https://github.com/ukkeyHG/UkkeyHG-RPG-Monster-Generator) がある。両者は同じ思想（カテゴリ別 Rank プロンプト・属性は本体ベイク・Scene は背景固定）で構築されているが、対象が「キャラクター（モンスター）」と「物体（アイテム）」で異なるため、プロンプトの記述軸が違う:

| 項目 | Monster Generator | Item Generator |
| :--- | :--- | :--- |
| 主軸 | 解剖学・ポーズ・戦闘姿勢 | 形状・配置・視点 |
| 属性のベイク先 | 体毛・皮膚・体表 | 金属・木・革・布 |
| Rank の表現 | 装備の階段（素 → 重装 → 神聖鎧） | 装飾の階段（素 → 彫刻 → 神聖オーラ） |
| Scene | 戦闘の場（ダンジョン・墓地等） | 展示の場（白背景・木卓・祭壇等） |

ノード単体で完結するシンプルな構成（外部 DB やネットワーク呼び出しなし）。改造時はほぼ常に「データ追加・調整」か「合成ロジック変更」のどちらか。

## ファイル構成と役割

```
__init__.py                              # ノード登録のエントリポイント
rpg_item_generator.py                    # ノード本体・スタイル定義・プロンプト合成ロジック
rpg_item_data/
  __init__.py
  rpg_item_type_data.py                  # アイテム種別データ（20種、11カテゴリ）
  rpg_item_element_data.py               # 属性データ（None含む8種）
  rpg_item_rank_data.py                  # ランク（7種：希少度ベース）
  rpg_item_scene_data.py                 # 背景・ディスプレイ（6種）
README.md                                # ユーザー向け導入手順
```

`STYLE_DATA` だけは `rpg_item_generator.py` に直書き（Oil Painting / Cinematic Realistic / Anime Cel Shaded の3種、Monster Generator と共通）。スタイルの追加・変更時はここを編集する。

## データスキーマ

データファイルごとに辞書の値の形式が混在している:

- **辞書形式（カテゴリ付き）**: `{"category": "...", "prompt": "...", "negative_prompt": "..."}` … item_type
- **辞書形式（カテゴリなし）**: `{"prompt": "...", "negative_prompt": "..."}` … element / scene
- **文字列形式**: `"..."`（プロンプト文字列のみ） … rank の Common / Uncommon / Rare / Cursed / Artifact
- **カテゴリ別 dict**: `{"default": "...", "by_category": {...}}` … rank の Epic / Legendary

### Item カテゴリ（全 11 種）

各アイテムには `category` フィールドが必須。Epic / Legendary プロンプトはこのカテゴリ別に最適化されている:

| カテゴリ | 該当アイテム | 主軸 |
| :--- | :--- | :--- |
| `weapon_blade` | Sword / Greatsword / Dagger | 刃の彫刻・宝石付き鍔 |
| `weapon_axe` | Axe | 斧頭の彫刻・装飾的な柄 |
| `weapon_blunt` | Mace / Warhammer | 頭部の装飾・エネルギーまとう打面 |
| `weapon_polearm` | Spear / Halberd | 穂先の彫刻・宝石付きラングレット |
| `weapon_ranged` | Bow / Crossbow | リム端の宝石・神聖な弦 |
| `weapon_magic` | Staff / Wand | 焦点宝石・らせん状ルーン |
| `shield` | Shield / Tower Shield | 中央ボス・紋章・縁の聖光 |
| `armor_head` | Helmet | 兜の前頭飾り・宝石・聖光 |
| `armor_body` | Plate Armor / Chain Mail / Robe | 胸部の彫刻・縁取り・宝石 |
| `armor_hands` | Gauntlets | 手甲の彫刻・関節宝石 |
| `armor_feet` | Boots | バックル・つま先の宝石 |

新アイテム追加時は適切なカテゴリを必ず指定すること。Rank データ側で category に応じた個別プロンプトを定義している。

### アイテムプロンプトと Rank の責任分離（重要）

アイテムプロンプトと Rank プロンプトの**役割を明確に分離**することで、ランク間の進化が AI に伝わりやすくなる:

| 層 | 含めるべき要素 | 含めてはいけない要素 |
| :--- | :--- | :--- |
| **Item Type** | 形状（刃・柄・鍔・斧頭・盾面）、基本配置、絶対不変のアイデンティティ | **装飾バリアント（ジェム・彫刻・聖光）** |
| **Rank** | 装飾レベル（彫刻・宝石・グロー・聖オーラ） | アイテム種別の上書き |
| **Element** | 全表面の属性カラー・属性エフェクト | 装飾やアイテムの上書き |
| **Scene** | 背景・ディスプレイ | アイテム本体への干渉 |

**正しい設計**:
アイテム種別は「素の形状」だけを描写し、Rank が「Common = 素 / Uncommon = 軽彫刻 / Rare = 彫刻+小宝石 / Epic = 多宝石+魔法輝き / Legendary = 黄金聖オーラ / Cursed = 邪悪暗黒 / Artifact = 風化古代」のように装飾を進化させる。これにより**ランクによる視覚的進化階段**が成立する。

### 強調するとクロップされる現象（注意）

アイテムプロンプトで特定の部位（`pommel` / `cross-guard` / `axe head` 等）を**多重に強調**すると、AI がその部位に視覚的見どころが集中していると判断し、**カメラがそこに寄ってクロップされる**（柄が切れる、刃先が切れる等）。

**回避策**:
1. **全体ショット指定を強ウェイトで明示**: `(full weapon visible from pommel to blade tip, entire weapon shown in frame:1.4)` を先頭に置く
2. 強調部位を**分散**させる（柄・鍔・刃身にバランス良く要素を持たせる）
3. 配置バリアントに `entire weapon` を含める: `{laid horizontally|standing upright|placed diagonally}`
4. ネガティブに `cropped, partial view` を入れる手もある

### Epic / Legendary で起こりがちな飾りの過剰積み

豪華な装飾（多重宝石・グロー・聖オーラ・後光・古代ルーン等）が**画面に集中**するため、AI のカメラが**装飾部位にズーム**して刃先や底部が切れがち。

**回避策**:
1. **`(full weapon visible from grip to tip:1.4)` をアイテム種別の冒頭で固定**
2. **視点バリアントを統一感ある角度に絞る**: `{three-quarter view|side profile view|front-facing display angle}`
3. **ネガティブで partial 表現を抑制**: `cropped weapon, partial view, only the head visible`

### CLIP トークンチャンク分布と framing 失敗の関係（重要）

CLIPTextEncode は ~75 トークンごとにチャンク分割し、**第 1 チャンクが最強の影響力**を持つ。プロンプト構成順は `Style → Item → Element → Rank → Scene` なので:
- Style(50) + Item(50-100) で第 1 チャンク埋まる
- Rank(200-400 トークン) は第 2 チャンク以降に押し出される
- Rank 内に書いた framing 指示（`full weapon visible:1.4` 等）も第 2 チャンク以降になり、影響力が弱まる

**Legendary が部分クロップしやすい本質的理由**:
- Legendary は装飾・聖光・宝石・ルーンで **400 トークン超**になりがち
- framing 指示が 4 〜 5 チャンク目に入ると、AI のカメラ位置決定にほぼ届かない

**確実な解決策**:
1. **framing 指示を Item Type プロンプトの先頭に置く**（CLIP 第 1 チャンクに入る）
   ```
   "(full weapon visible from pommel to blade tip, entire weapon shown in frame:1.4), ..."
   ```
2. **Item Type の negative_prompt に framing 除外語を追加**（CLIP は negative も別途処理するため独立して効く）

### CLIP reverse-prompt effect（重要・反直感的）

**「描いてほしくないもの」を執拗に書くと、AI はそれを意識して逆に描いてしまう**現象がある。これは CLIP の attention 機構の特性で、Positive/Negative 関係なく**言及した概念が活性化**される。

**判断基準**:
- ✅ Negative に書いて効くもの: 完全に別カテゴリの概念（`person holding`, `multiple items`, `modern weapon`, `kitchen knife` 等）
- ❌ Negative に書くと逆効果: 描いてほしいものと**同じカテゴリの概念の数違い**（例: 「a single sword」を出したい時に negative に `two swords, three swords, multiple blades` と並べると、刃の概念が活性化して逆効果になりがち）

### 意図しない属性カラー誘発ワード（要注意リスト）

特定のワードは AI の学習データで強い属性連想を持っており、「**None 属性**」のはずなのに勝手に Fire/Poison/Light 等の色合いを発動させる。Epic/Legendary/Cursed のような長文 override で**気付かずに大量採用**してしまうので要注意。

#### 🔥 Fire / 赤を呼ぶワード（None 属性が炎化する）

| ワード | 連想 | 安全な代替 |
| :--- | :--- | :--- |
| `infernal` | hellfire（特に強力） | `dark divine` `shadow` `abyssal` `dread` |
| `blazing` | 燃え盛る炎 | `shimmering` `radiating` `glowing` |
| `burning` | 燃焼 | `filled with` `shining` `glowing` |
| `embers` | 火の粉 | `dust` `motes of light` |
| `red runes` | 赤色 | `glowing arcane runes` |
| `crimson aura` | 赤いオーラ | `dark aura` `menacing haze` |

#### 🟢 Poison / 緑紫を呼ぶワード

| ワード | 連想 | 安全な代替 |
| :--- | :--- | :--- |
| `toxic` | 直接「毒」 | `unnatural` |
| `sickly` | 病的＝緑紫 | `wrong` `eerie` |
| `necrotic` | 壊死＝緑紫 | `eldritch` `wrong` |
| `corrupted` | 腐敗（多用注意） | `warped` `twisted` |
| `ichor` | 毒液 | `dark fluid` |

**設計原則**: 弱重みなら影響軽微でも、`(:1.5)` `(:1.6)` のような強重みブロックに含めると CLIP attention を強く支配する。**長い override を書く時は危険ワードのスキャンを必ず実施**。

注意: `Cursed` ランクでは意図的に「邪悪な赤」を使うので、`crimson` `blood red` `dark purple` を**敢えて活性化**させている。逆に `Epic` / `Legendary` では `divine gold` `radiant white` を中心にして、Fire 連想を避ける。

### Rank プロンプトの解決ロジック（4 段階優先）

`generate_prompt` 内で `resolve_rank_prompt()` が呼ばれ、以下の順で解決:

1. **アイテム固有 `rank_overrides[rank]`**（最優先・脱出ハッチ）
2. Rank データの `by_category[item.category]`
3. Rank データの `default`
4. プレーン文字列はそのまま

これにより、例えば **Sword × Epic** は `weapon_blade` 用の「刃の彫刻 + 鍔の宝石」プロンプトを選び、**Plate Armor × Epic** は `armor_body` 用の「胸部装飾 + 縁取り」プロンプトを選ぶ。

### `rank_overrides` を使うべきケース

カテゴリ共通プロンプトとアイテムの主張がコンフリクトしている場合に、アイテム側で個別 Rank プロンプトを定義する:

```python
"Sword": {
    "category": "weapon_blade",
    "prompt": "...",
    "rank_overrides": {
        "Epic": "...(Sword 専用 Epic、Greatsword と区別したい時)..."
    }
}
```

すべてのアイテムに override を書く必要はない。**コンフリクトが視覚的に出てから個別対応**で十分。現状の実装ではすべてのアイテムが category 経由で Epic / Legendary を共有している（コンフリクトなし）。

合成ロジック (`generate_prompt`) は `isinstance(entry, dict)` で両方を吸収しているので、新規エントリ追加時はどちらの形式でも動く。ただし**そのファイル内で形式を統一する**こと。

### プロンプト中のバリアント記法

`{a|b|c}` 形式を `resolve_prompt_variants_with_trace` がランダム選択する。Python の標準 random を使用（seed 固定なし）。ネスト不可（パターンは `[^{}]+`）。

例: `"{laid horizontally|placed diagonally|standing upright}"` → どれか1つに置換。

> **キャッシュ無効化（IS_CHANGED）**: `RPGItemGenerator.IS_CHANGED` が毎回 `random.random()` を返すように設定されているため、Queue Prompt のたびにノードが再実行され、バリアントが毎回新しく抽選される。同じ入力でも、Queue ごとに **配置・視点・装飾が変わる** ガチャ的挙動になる。

## プロンプト合成順序（重要）

`generate_prompt` での連結順は意図的に決まっている：

1. **スタイル**（先頭・絶対優先）— 画風キーワードは強い側に置く
2. アイテム種別（本体）
3. 属性（装飾）
4. ランク（希少度・装飾レベル）
5. シーン（背景・ディスプレイ）

ポジティブは `"{style_positive} {content_prompt}"`（スタイルとコンテンツの間はスペース、コンテンツ内はカンマ）。ネガティブは全部カンマ連結で、共通ネガティブ（frame / text / watermark / person holding など）が先頭に固定で入る。

`steps` / `cfg` はスタイル既定値に `steps_offset` / `cfg_offset` を加算。`sampler_name` / `scheduler` はスタイル既定値そのまま（オフセット非対応）。

## ComfyUI との連携で注意すべき点

- **CLIP エンコード**は ComfyUI の `nodes.CLIPTextEncode` を直接 import して使用。ノード内部で `encoder.encode(clip, text)[0]` の戻り値を CONDITIONING として返す。
- **sampler_name / scheduler の型**は `nodes.KSampler.INPUT_TYPES()` から動的に取得して `RETURN_TYPES` に流用している。これにより KSampler 側が更新されても型ミスマッチを起こさない。import 失敗時のハードコードフォールバックあり。
- ノード登録名は `UkkeyHG-RPG-Item-Generator`、表示名は `RPG Item Generator (UkkeyHG)`、カテゴリは `UkkeyHG/RPG`。

## 改造時のチェックリスト

### アイテム種別／属性／シーンを追加する
1. 該当データファイルの辞書に新規キーを追加（`prompt` / `negative_prompt`）。
2. `prompt` には `{a|b|c}` バリアントを2〜3個以上入れて画一化を避ける。
3. `negative_prompt` には他のアイテムに化けるのを防ぐワード（例: 武器なら `person holding, hand gripping, complete suit of armor`）を入れる。
4. アイテム追加時は新カテゴリを増やすかどうかを判断し、増やす場合は Rank データの `by_category` にも対応する Epic / Legendary を必ず追加する。

### ランクを追加する
- 値の形式は文字列（全カテゴリ共通プロンプト）または `{"default": ..., "by_category": ...}`（カテゴリ別プロンプト）。
- 追加先は `rpg_item_data/rpg_item_rank_data.py`。
- 「希少度」軸（Common 〜 Legendary）と「特殊系」軸（Cursed / Artifact 等）を混ぜているので、命名は方向性が一目で分かるものに。

### スタイルを追加する
- `rpg_item_generator.py` の `STYLE_DATA` に1エントリ追加。`positive` / `negative` / `steps` / `cfg` / `sampler_name` / `scheduler` の6キーを必ず埋める。
- `sampler_name` は ComfyUI 側で実在するものを指定（フォールバックリストや KSampler の入力候補を参照）。

### 出力ピンを増やす／変える
- `RETURN_TYPES` と `RETURN_NAMES` の順序・要素数を必ず一致させる。
- `generate_prompt` の戻り値タプルも同じ順序で更新する。

### 共通ネガティブを変える
- `generate_prompt` 内 `resolved_negatives` の初期リストを編集。
- **意図的に外している語**:
  - `photo` … Cinematic Realistic スタイルの `RAW photo, hyperrealistic` を殺さないため。代わりに非写実スタイル（Oil Painting / Anime Cel Shaded）の各 negative 側で `photo` を持たせている

### 属性プロンプトを書くときの注意（最重要）

**ポジティブ側は 4 層のウェイト構成**で書く:

```
(:1.5) 全表面（金属/木/革/布）の色塗り替え   ← "metal, wood, leather and fabric surfaces deeply colored ..."
(:1.5) アイテム本体への完全エフェクト被覆     ← "item completely engulfed/wrapped in ..."
(:1.4) 全体の染色詳細                         ← "every surface deeply tinted ..."
(:1.3) 表面エフェクト                         ← "frost crystals along the edges, ..."
(:1.0) 補助記述                               ← グロー・霧・粒子など
```

なぜ多層必要か:
- 表面エフェクトだけ書くと、AI が「炎をアイテムの周りに置く」だけで**素材色はデフォルト**（剣 = 銀、弓 = 茶）のまま残してしまう
- 表面塗り替えを最強ウェイトで先頭に置くことで、アイテムの学習バイアスを上書きできる

**やってはいけないこと**:
- ❌ `surroundings filled with intense heat` などの**環境記述**
  - AI が属性を背景に逃がして「炎を背景にした剣」になる
- ❌ アイテム種別固有の語（`blade`, `haft`, `bowstring` 単独）
  - 全 20 種で共通する `metal, wood, leather, fabric` の汎用語で書く
- ❌ 汎用的な色名/材質名をネガティブに入れる（`red, blue, green, light, flesh` 等）
  - シーン/種別のポジティブを巻き添えで殺す

**ネガティブの正しい書き方**: 「**対義属性のエフェクトがアイテム本体に乗ったらおかしいもの**」を narrow に列挙する（例: Fire なら `icicles, frost coating, freezing aura`）。

### Scene プロンプトを書くときの注意

Scene はプロンプト末尾に置かれるため、重みなしでは Item/Element/Rank に必ず負ける。**3 層ウェイト構造**を必須:

```
(:1.5) 背景の本質宣言       ← "set on a ... display"
(:1.4) 視覚要素を背景固定   ← "in the background" を明示してアイテム本体に乗らないように
(:1.0) 補助記述             ← 雰囲気・小道具
```

**ネガティブには「他シーンへの汚染防止」を明示**:
- White Studio の場合、Fire 属性のアイテムを出したときに AI が `outdoor volcanic landscape` 化させないよう、`outdoor scene, lava field` を明示的に拒否
- Wooden Table は `modern table, sterile lab background` を、Altar は `kitchen, plain studio` を拒否

### 属性のシーン汚染とその対策

属性プロンプトを `(:1.5)` 強重みで **本体バインド**しても、AI は学習バイアスから**属性を背景にも適用**しがち。Item Generator は基本的に商品撮影調なのでモンスター版より影響は軽いが、`Treasure Pile` や `Stone Pedestal` のような環境系シーンでは依然として汚染が起きる。

**前提（重要）**:
SDXL モデルの学習バイアスにより、属性 Element が「**Element Domain 効果**」として周囲環境に汚染することは**完全には抑制できない**。
- プロンプトのみで 80〜85% の seed では問題ない結果が出る
- 残り 15〜20% で背景に氷塊・焚火・電光が残る → これは**仕様**

**対策（4 段階）**:
1. **Element の negative に屋外シーン汚染ワードを追加**:
   - Fire neg: `outdoor volcanic landscape, lava field, scene replaced by lava environment`
   - Ice neg: `outdoor snowy landscape, snowy village, scene replaced by snowy environment`
   - 他属性も同様
2. **Scene のウェイトを `(:1.4)` → `(:1.5)` に底上げ**して Element と互角に競合させる
3. **Scene の prompt に背景タイプを明示**（White Studio / Black Velvet など環境系でないシーンは特に有効）
4. **Scene の negative に屋外気象キーワードを追加**

### Rank プロンプトを書くときの注意

属性・シーンと同じ 3 層ウェイト構造を採用:

```
(:1.5) ランクの本質宣言   ← "legendary divine artifact, mythical god-tier item"
(:1.4) 視覚フレーバー     ← 後光・粒子・紋様等の具体描写
(:1.0) 補助記述           ← 補強
```

**サイズ語（`colossal` / `massive scale`）は避ける** — 小型アイテム（Dagger / Wand 等）と衝突するため。代わりに「装飾・後光・粒子・紋様」のサイズ非依存な要素で威厳を表現する。Two-handed 武器系（Greatsword / Halberd / Tower Shield）は Item Type プロンプト側で `massive towering` を主張しているので、Rank 側で重ねる必要はない。

## Git 運用

- ブランチは `master` 単一運用。
- 改造後は `git status` / `git diff` で意図しない範囲（特に `__pycache__/`）が混ざっていないか確認する。`.gitignore` で除外済みだが念のため。

## 開発環境

- **OS**: Windows 11
- **Shell**: PowerShell 7 (pwsh) ※ユーザーのデフォルト
- **ComfyUI**: `C:\Project\ComfyUI\` 配下にインストール済み
- **このカスタムノード**: `C:\Project\ComfyUI\custom_nodes\UkkeyHG-RPG-Item-Generator\`

### ★ 基準モデル（プロンプト最適化の前提）

本ノードのプロンプトとパラメータ既定値は下記モデルでチューニング・検証されている:

- **DreamShaper XL Lightning DPM++ SDE** (`dreamshaperXL_lightningDPMSDE.safetensors`)
- ファミリー: SDXL Lightning 系（少ステップ高品質）
- **`STYLE_DATA` の既定値が Lightning 前提**で固定されている:
  - Oil Painting: 8 steps / 2.0 cfg / dpmpp_sde / karras
  - Cinematic Realistic: 8 steps / 1.8 cfg / dpmpp_sde / karras
  - Anime Cel Shaded: 8 steps / 2.5 cfg / dpmpp_sde / karras
- 標準 SDXL モデルを使う場合は `steps_offset` / `cfg_offset` で +20〜+27 / +4〜+6 を加算

**プロンプト改造時の注意**:
- 重み構文 `(text:1.5)` を多用しているため、ウェイトを正しく解釈する SDXL ベースモデル前提
- `{a|b|c}` variant 構文も同様に SDXL 系で動作確認済み
- FLUX / SD3.5 / Pony 系では構文・解釈が違うため動作未保証
- プロンプト変更時は基準モデルで再テストし、Tier 1（Sword / Plate Armor / Shield 等の代表アイテム）で挙動確認してから commit する

### コマンド実行時の使い分け

| 用途 | 推奨ツール | 理由 |
| :--- | :--- | :--- |
| ファイル一覧・git・gh・python など普通のコマンド | **PowerShell tool** | PowerShell 7 はパイプ・`&&`/`\|\|` チェーン演算子・三項演算子に対応。ネイティブで動く |
| POSIX 専用構文が必要な時 (`{a,b,c}` 展開、複雑な `awk`/`sed` パイプ等) | **Bash tool** | Git Bash 経由で動作 |
| ファイル検索・grep | **Glob / Grep ツール** | 専用ツールが最適化されている |
| ファイル読み書き | **Read / Write / Edit ツール** | 専用ツールを使う |

### このプロジェクト特有のコマンド例

```powershell
# ComfyUI 再起動（コード変更を反映するため必須）
# - Windows Terminal 上の ComfyUI を Ctrl+C で止めて再起動
# - もしくは ComfyUI Manager の "Restart" ボタン

# キャッシュ削除（プロンプト変更が反映されない時）
Remove-Item rpg_item_data\__pycache__\*.pyc -Force

# 全カテゴリの存在を検証
python -c "from rpg_item_data.rpg_item_type_data import ITEM_TYPE_DATA; print(set(v['category'] for v in ITEM_TYPE_DATA.values()))"

# Epic / Legendary が全カテゴリをカバーしているか確認
python -c "
from rpg_item_data.rpg_item_type_data import ITEM_TYPE_DATA
from rpg_item_data.rpg_item_rank_data import ITEM_RANK_DATA
cats = set(v['category'] for v in ITEM_TYPE_DATA.values())
for rank in ('Epic', 'Legendary'):
    missing = cats - set(ITEM_RANK_DATA[rank]['by_category'].keys())
    print(f'{rank} missing:', missing or 'OK')
"
```

## 動作確認

ComfyUI 内でノードとして動かすしか確認手段がない（単体テストなし）。Python としては `from nodes import CLIPTextEncode` が ComfyUI ランタイム前提なので、リポジトリ単体で `python rpg_item_generator.py` してもエラーになる点に注意。

改造後は ComfyUI を**再起動**しないと変更が反映されない（custom_nodes は起動時 import）。
