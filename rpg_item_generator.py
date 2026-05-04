import random
import re
from nodes import CLIPTextEncode
from .rpg_item_data.rpg_item_type_data import ITEM_TYPE_DATA
from .rpg_item_data.rpg_item_element_data import ITEM_ELEMENT_DATA
from .rpg_item_data.rpg_item_rank_data import ITEM_RANK_DATA
from .rpg_item_data.rpg_item_scene_data import ITEM_SCENE_DATA


# ComfyUI の KSampler から直接型定義を取得して型ミスマッチを回避する
try:
    import nodes
    # KSampler の入力型定義（リスト）をそのまま取得して「自分の出力型」として利用する
    _ks_input = nodes.KSampler.INPUT_TYPES()["required"]
    SAMPLER_TYPE = _ks_input["sampler_name"][0]
    SCHEDULER_TYPE = _ks_input["scheduler"][0]
except Exception as e:
    # 失敗した場合のフォールバック
    SAMPLER_TYPE = ["euler", "euler_ancestral", "heun", "dpm_2", "dpm_2_ancestral", "lms", "dpm_fast", "dpm_adaptive", "dpmpp_2s_ancestral", "dpmpp_sde", "dpmpp_sde_gpu", "dpmpp_2m", "dpmpp_2m_sde", "dpmpp_2m_sde_gpu", "ddpm", "lcm"]
    SCHEDULER_TYPE = ["normal", "karras", "exponential", "sgm_uniform", "simple", "ddim_uniform"]

# 高品質なスタイルプリセット
# 既定値は推奨モデル `DreamShaper XL Lightning DPM++ SDE` 前提でチューニング:
#   Steps 8 / CFG 1.8〜2.5 / Sampler: dpmpp_sde / Scheduler: karras
# 通常の SDXL モデル（非 Lightning）を使う場合はノードの steps_offset / cfg_offset で
# それぞれ +20〜+27 / +4〜+6 を加算して標準値（30 steps / 6.5〜8 CFG）に戻す。
STYLE_DATA = {
    "Oil Painting": {
        "positive": (
            "Masterpiece dark fantasy oil painting, heavy impasto brushstrokes, realistic paint texture, "
            "moody chiaroscuro lighting, deep shadows, rich dramatic colors, "
            "90s classic high-fantasy RPG manual item illustration aesthetic, "
            "extremely detailed, fine art, professional oil on canvas. NO UI, NO TEXT."
        ),
        "negative": "anime, digital, 3d, photo, futuristic, minimalist, bright colors, flat lighting, clean lines",
        "steps": 8,
        "cfg": 2.0,
        "sampler_name": "dpmpp_sde",
        "scheduler": "karras"
    },
    "Cinematic Realistic": {
        "positive": (
            "Cinematic dark fantasy product photography, highly detailed item textures, subsurface scattering on gemstones, "
            "moody chiaroscuro lighting, volumetric mist, realistic metal and leather, 8k UHD, RAW photo, "
            "hyperrealistic, extremely detailed. NO UI, NO TEXT."
        ),
        "negative": "anime, painting, drawing, illustration, sketch",
        "steps": 8,
        "cfg": 1.8,
        "sampler_name": "dpmpp_sde",
        "scheduler": "karras"
    },
    "Anime Cel Shaded": {
        "positive": (
            "Stylized 2D anime style item illustration, clean lineart, flat cel shading, vibrant colors, "
            "vivid high-quality anime illustration, JRPG item icon aesthetic, crisp edges, "
            "bold colors, simple shading. NO 3D, NO REALISTIC, NO OIL PAINTING, NO TEXTURE, NO TEXT."
        ),
        "negative": (
            "realistic, 3d, photo, oil painting, sketch, messy lines, blurry, distorted, grainy, "
            "detailed texture, realistic skin, noise, canvas texture, heavy brushstrokes"
        ),
        "steps": 8,
        "cfg": 2.5,
        "sampler_name": "dpmpp_sde",
        "scheduler": "karras"
    }
}

def resolve_prompt_variants_with_trace(text):
    if not text: return "", []
    pattern = r"\{([^{}]+)\}"
    selections = []
    def replacer(match):
        choice = random.choice(match.group(1).split("|"))
        selections.append(choice)
        return choice
    return re.sub(pattern, replacer, text), selections


def resolve_categorized_entry(entry, category):
    """
    Rank などのカテゴリ別プロンプトを解決する。
    entry が dict で 'by_category' キーを持つ場合、アイテムカテゴリで引いて該当プロンプトを返す。
    該当カテゴリが無ければ 'default' にフォールバック。
    それ以外（プレーン文字列、または通常の dict）はそのまま返す。
    """
    if isinstance(entry, dict) and "by_category" in entry:
        return entry["by_category"].get(category, entry.get("default", ""))
    return entry


def resolve_rank_prompt(item_entry, rank_name, rank_entry, category):
    """
    Rank プロンプトを優先順位付きで解決する:
      1. アイテム固有 rank_overrides[rank_name]  ← 最優先（特殊アイテムの脱出ハッチ）
      2. カテゴリ別 by_category[category]        ← 通常
      3. default                                  ← フォールバック
      4. プレーン文字列はそのまま
    """
    # 1. item-level override (highest priority)
    if isinstance(item_entry, dict):
        overrides = item_entry.get("rank_overrides", {})
        if rank_name in overrides:
            return overrides[rank_name]
    # 2-4. fall through to category resolution
    return resolve_categorized_entry(rank_entry, category)

class RPGItemGenerator:
    @classmethod
    def IS_CHANGED(cls, **kwargs):
        # 毎回違う値を返して ComfyUI のノードキャッシュを無効化する。
        # これにより Queue Prompt のたびに generate_prompt が再実行され、
        # プロンプト中の {a|b|c} バリアント（配置・視点・装飾等）が毎回新しく抽選される。
        return random.random()

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clip": ("CLIP",),
                "style": (list(STYLE_DATA.keys()),),
                "item_type": (list(ITEM_TYPE_DATA.keys()),),
                "element": (list(ITEM_ELEMENT_DATA.keys()),),
                "rank": (list(ITEM_RANK_DATA.keys()),),
                "scene": (list(ITEM_SCENE_DATA.keys()),),
                "steps_offset": ("INT", {"default": 0, "min": -30, "max": 30, "step": 1}),
                "cfg_offset": ("FLOAT", {"default": 0.0, "min": -10.0, "max": 10.0, "step": 0.1}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "CONDITIONING", "CONDITIONING", "INT", "FLOAT", SAMPLER_TYPE, SCHEDULER_TYPE, "STRING")
    RETURN_NAMES = (
        "positive_text",
        "negative_text",
        "conditioning_positive",
        "conditioning_negative",
        "steps",
        "cfg",
        "sampler_name",
        "scheduler",
        "filename_prefix"
    )
    FUNCTION = "generate_prompt"
    CATEGORY = "UkkeyHG/RPG"

    def generate_prompt(self, clip, style, item_type, element, rank, scene, steps_offset, cfg_offset):
        # アイテム種別のカテゴリを引いて Rank をカテゴリ別プロンプトに解決
        # 優先順位: item.rank_overrides > Rank.by_category > Rank.default > 文字列素通し
        item_entry = ITEM_TYPE_DATA[item_type]
        item_category = item_entry.get("category", "default") if isinstance(item_entry, dict) else "default"
        rank_entry = resolve_rank_prompt(item_entry, rank, ITEM_RANK_DATA[rank], item_category)

        # データの役割に応じた順序付け
        order = [
            item_entry,                  # アイテム本体
            ITEM_ELEMENT_DATA[element],  # 属性装飾
            rank_entry,                  # 希少度/装飾レベル（カテゴリ別解決済み）
            ITEM_SCENE_DATA[scene]       # 背景・ディスプレイ
        ]

        resolved_positives = []
        # 基本的なネガティブセット（枠線・文字・署名抑制）
        # 意図的に外しているもの:
        #   - photo: Cinematic Realistic スタイルの "RAW photo" を殺さないため。各非写実スタイルの negative 側に photo を持たせている
        #   - person/character: アイテム単体を強制したいので一括で外したいが、Type ごとの negative で個別に "person holding"
        #     "hand gripping" を入れている方が安全（種別に特化した除外語が効きやすい）
        resolved_negatives = [
            "modern, sci-fi, "
            "person holding the item, hand gripping, character in frame, warrior posing with item, "
            "frame, border, boxed, picture frame, cropping, margins, bleed, canvas frame, "
            "text, watermark, signature, letters, artist name, logo, words, digits, item stats, label, price tag"
        ]
        all_selections = []

        for entry in order:
            p, n = ("", "")
            if isinstance(entry, dict):
                p, n = entry.get("prompt", ""), entry.get("negative_prompt", "")
            else:
                p = str(entry)

            if p:
                res, sel = resolve_prompt_variants_with_trace(p)
                resolved_positives.append(res)
                all_selections.extend(sel)
            if n:
                res_n, _ = resolve_prompt_variants_with_trace(n)
                resolved_negatives.append(res_n)

        # 選択されたスタイル設定を取得
        style_config = STYLE_DATA.get(style, STYLE_DATA["Oil Painting"])
        style_positive = style_config["positive"]
        style_negative = style_config["negative"]

        # KSampler 推奨値 + オフセット適用
        steps = max(1, style_config["steps"] + steps_offset)
        cfg = max(0.0, style_config["cfg"] + cfg_offset)
        sampler_name = style_config["sampler_name"]
        scheduler = style_config["scheduler"]

        # パラメータ設計の再構築：
        # 1. スタイル(画風)を最優先(先頭)にする
        # 2. アイテム以下をカンマで結合
        # 3. 画風と内容をピリオドで区切る
        content_prompt = ", ".join(filter(None, resolved_positives))
        final_positive = f"{style_positive} {content_prompt}"

        # スタイル固有のネガティブがある場合は追加
        if style_negative:
            resolved_negatives.insert(0, style_negative)

        final_negative = ", ".join(filter(None, resolved_negatives))

        # Encode prompts
        encoder = CLIPTextEncode()
        encoded_positive = encoder.encode(clip, final_positive)[0]
        encoded_negative = encoder.encode(clip, final_negative)[0]

        # filename_prefix: 全小文字・スペースは _ に置換（例: sword_fire_legendary, plate_armor_ice_epic）
        prefix = "_".join(s.lower().replace(" ", "_") for s in (item_type, element, rank))

        return (
            final_positive,
            final_negative,
            encoded_positive,
            encoded_negative,
            steps,
            cfg,
            sampler_name,
            scheduler,
            prefix
        )

NODE_CLASS_MAPPINGS = {"UkkeyHG-RPG-Item-Generator": RPGItemGenerator}
NODE_DISPLAY_NAME_MAPPINGS = {"UkkeyHG-RPG-Item-Generator": "RPG Item Generator (UkkeyHG)"}
