# RPG Item Generator

RPG用のアイテム画像（武器・防具・盾）を生成するための ComfyUI カスタムノードです。

## 概要

このツールは、クラシックなダークファンタジーの世界観にマッチした RPG アイテム画像を生成するためのプロンプトを自動構成します。
スタイル・アイテム種別・属性・ランク・シーンを選択することで、最適なポジティブ/ネガティブプロンプト + KSampler 推奨値（steps / cfg / sampler / scheduler）を出力します。

## 推奨モデル

> [!IMPORTANT]
> **本ノードは下記モデルでチューニング・検証されています**:
>
> ★ **DreamShaper XL Lightning DPM++ SDE** (`dreamshaperXL_lightningDPMSDE.safetensors`)
>
> - 入手先: https://civitai.com/models/112902/dreamshaper-xl
> - 配置: `ComfyUI/models/checkpoints/`
>
> 他モデルでも動作はしますが、Lightning 系以外を使う場合はノードの `steps_offset` / `cfg_offset` でそれぞれ +20〜+27 / +4〜+6 を加算して標準値（30 steps / 6.5〜8 CFG）に戻してください。

## 構成

- `rpg_item_generator.py`: ComfyUI 用のカスタムノード本体。
- `rpg_item_data/`: アイテム種別・属性・ランク・シーンの定義データ。
- `CLAUDE.md`: 開発・改造時の設計方針メモ。

## 導入方法

1. ComfyUI の `custom_nodes` ディレクトリに移動します。
2. このリポジトリをクローンします。
   ```bash
   git clone https://github.com/ukkeyHG/UkkeyHG-RPG-Item-Generator.git
   ```
3. ComfyUI を再起動すると、`UkkeyHG/RPG` カテゴリに `RPG Item Generator (UkkeyHG)` ノードが追加されます。
4. 推奨モデル（DreamShaper XL Lightning DPM++ SDE）を `ComfyUI/models/checkpoints/` に配置します。

## 使い方の概要

1. `Load Checkpoint` ノードで推奨モデルをロード
2. `RPG Item Generator (UkkeyHG)` ノードに `clip` を接続
3. Style / Item Type / Element / Rank / Scene を選択
4. Lightning モデル使用時はそのまま、通常 SDXL モデル時は `steps_offset` / `cfg_offset` を加算
5. `KSampler` ノードに各出力を接続して生成

## 入力パラメータ

| 入力 | 種類 | 説明 |
| :--- | :--- | :--- |
| `clip` | CLIP | チェックポイントの CLIP 出力 |
| `style` | 画風 | Oil Painting / Cinematic Realistic / Anime Cel Shaded |
| `item_type` | アイテム種別 | 武器12種 + 盾2種 + 防具6種 (計20種) |
| `element` | 属性 | None / Fire / Ice / Poison / Lightning / Dark / Light / Metal |
| `rank` | ランク (希少度) | Common / Uncommon / Rare / Epic / Legendary / Cursed / Artifact |
| `scene` | 背景・ディスプレイ | White Studio / Black Velvet / Wooden Table / Stone Pedestal / Treasure Pile / Altar |
| `steps_offset` | INT | 非 Lightning モデル使用時の steps 加算量 |
| `cfg_offset` | FLOAT | 非 Lightning モデル使用時の cfg 加算量 |

## アイテム種別とカテゴリ

20 種のアイテムは 11 カテゴリに分類され、Epic / Legendary プロンプトはカテゴリ別に最適化されています:

| カテゴリ | 該当アイテム |
| :--- | :--- |
| `weapon_blade` | Sword / Greatsword / Dagger |
| `weapon_axe` | Axe |
| `weapon_blunt` | Mace / Warhammer |
| `weapon_polearm` | Spear / Halberd |
| `weapon_ranged` | Bow / Crossbow |
| `weapon_magic` | Staff / Wand |
| `shield` | Shield / Tower Shield |
| `armor_head` | Helmet |
| `armor_body` | Plate Armor / Chain Mail / Robe |
| `armor_hands` | Gauntlets |
| `armor_feet` | Boots |

## ランクの段階

| ランク | コンセプト |
| :--- | :--- |
| `Common` | 一般グレード。装飾なし、量産品の質感 |
| `Uncommon` | 高品質グレード。簡単な装飾と研磨 |
| `Rare` | 上質グレード。精緻な彫刻、ジェムストーン |
| `Epic` | 魔導グレード。複数の宝石、魔法の輝き、エフェクト |
| `Legendary` | 神話グレード。黄金の聖オーラ、神聖ルーン、後光 |
| `Cursed` | 呪詛グレード。骨と鉄、邪悪な赤いルーン、暗黒のオーラ |
| `Artifact` | 古代遺物グレード。風化、苔、ひび割れ、忘れられた文明 |

## 出力

| 出力 | 種類 | 内容 |
| :--- | :--- | :--- |
| `positive_text` | STRING | 合成ポジティブプロンプト |
| `negative_text` | STRING | 合成ネガティブプロンプト |
| `conditioning_positive` | CONDITIONING | CLIP エンコード済みポジティブ |
| `conditioning_negative` | CONDITIONING | CLIP エンコード済みネガティブ |
| `steps` | INT | KSampler 推奨 steps（オフセット適用後） |
| `cfg` | FLOAT | KSampler 推奨 cfg（オフセット適用後） |
| `sampler_name` | SAMPLER | 推奨 sampler |
| `scheduler` | SCHEDULER | 推奨 scheduler |
| `filename_prefix` | STRING | `{item}_{element}_{rank}` 形式（例: `sword_fire_legendary`） |

## 関連プロジェクト

- [UkkeyHG-RPG-Monster-Generator](https://github.com/ukkeyHG/UkkeyHG-RPG-Monster-Generator) — 同じ思想で構築された RPG モンスター生成ノード。
