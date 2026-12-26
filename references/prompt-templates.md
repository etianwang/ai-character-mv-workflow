# Prompt Templates & Storyboard Formats

Use these structured templates across Phases 1–4 so every prompt stays clean,
consistent, and ready to copy-paste into the user's chosen models.

---

## 1. Character Visual DNA Card (Phase 1 Output)

Fill this out after inspecting the user's character reference photo via
`view_file`:

```markdown
### 角色视觉 DNA 档案（Character Visual DNA）
- **角色名称 / 代称**：[Name]
- **基础画风定位**：[e.g., 2D cinematic anime illustration / 写实人像 / 2.5D 半厚涂]
- **永久锁定特征（全片不变）**：
  - **脸型与五官**：[e.g., delicate anime face, soft jawline, gentle expression]
  - **眼睛特征**：[e.g., crimson eyes with distinct plum-blossom shaped pupils]
  - **发型发色**：[e.g., waist-length dark brown twin-tails, blunt bangs with side locks]
  - **体型与气质**：[e.g., slender young woman, playful yet wistful vibe]
  - **标志性元素 / 彩蛋**：[e.g., red plum blossom hairpins, tiny cute white ghost companion]
- **可替换槽位（随分镜变化）**：服装、动作姿势、场景环境、时间与天气光影
- **英文核心锚点词（注入每条生图提示词）**：
  `[concise English identity anchor string, excluding original outfit]`
- **中文核心锚点词（适配国内模型）**：
  `[concise Chinese identity anchor string, excluding original outfit]`
```

---

## 2. Master Storyboard & Intercutting Table (Phase 2 Output)

Use the **「表演线 + 回忆蒙太奇交叉剪辑」** structure:
- **Track A（常驻主场景 / 表演线）**：**1–3 个**（灵活按歌曲长度与情绪段落决定，标记为 `A1`..`A3`），负责锚定“当下时空”。
- **Track B（回忆 / 换装碎片分镜）**：**至少 10 个**（标记为 `B01`..`B10+`），景别交替（特写 / 中近景 / 中景 / 远景），营造情绪走马灯节奏。

```markdown
### 全局视觉锚点（Global Style Block）
- **画幅比例**：9:16 竖屏
- **统一画风**：[e.g., nostalgic 2D anime film illustration, warm halation/bloom, soft cinematic lighting, subtle film grain]
- **主场景 vs 回忆色调微差（可选）**：[e.g., Track A 略偏静谧冷蓝/暮色，Track B 偏温暖怀旧琥珀光，保持同一笔触与颗粒感]
- **负面约束**：no deformed hands, no extra fingers, no text/watermark, no 3D plastic render, keep original character face and hair strictly consistent

#### Track A：常驻主场景（1–3 个）
| 编号 | 主场景定位 | 场景描述 | 常驻服装 | 建议景别变体 | 预留动态元素 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| A1 | 主歌/开篇锚点 | ... | ... | 中近景 / 特写 | 微风拂发、呼吸微动、光斑 |
| A2（选填） | 副歌情绪锚点 | ... | ... | 近景 / 侧脸 | 窗外雨丝 / 灯光微闪 |
| A3（选填） | 高潮/尾声锚点 | ... | ... | 远景 / 仰拍 | 飘雪 / 尘埃光束 |

#### Track B：回忆 / 换装碎片分镜（≥ 10 个）
| 编号 | 景别与构图 | 场景描述 | 服装描述 | 情绪/光影 | 预留动态元素 | 建议时长 | 对应歌词（选填） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| B01 | 中近景 | ... | ... | ... | 细雨、发丝微动 | 2.5s | ... |
| ... | ... | ... | ... | ... | ... | ... | ... |
| B10 | 远景/背影回眸 | ... | ... | ... | 尘埃光斑、柔光 | 3.0s | ... |

#### 交叉剪辑编排参考（Intercutting Sequence）
- **1 个主场景示例**：`A1(起) → B01 → B02 → A1(变景/续段) → B03 → B04 → B05 → A1(特写) → B06 → B07 → B08 → B09 → B10 → A1(渐黑收尾)`
- **2–3 个主场景示例**：`A1 → B01 → B02 → A2 → B03 → B04 → B05 → A1/A3 → B06 → B07 → B08 → A2 → B09 → B10 → A3/A1(渐黑收尾)`
```

---

## 3. Image Generation Prompt Templates (Phase 3 Output)

### A. Midjourney / Niji 8 Style Template (English)

```text
[Shot Framing & Composition], [Locked Character DNA Anchor], wearing [Detailed New Outfit], [Subtle Pose & Expression], in [Detailed Scene & Background Props], [Lighting, Weather & Atmospheric Elements], [Global Style Block] --ar 9:16 --niji 8
```

> Reference usage notes to include for the user:
> - Attach the uploaded character photo via Niji 8's character consistency /
>   reference editor (or `--oref <url> --ow 100` in MJ V7; lower `--ow` if the
>   old outfit bleeds through).
> - After picking your favorite first shot, optionally reuse it as a style
>   reference (`--sref <url>`) for subsequent shots to lock color & brushwork.
> - For Track A anchor scenes that recur 3+ times, optionally generate 2
>   framings (e.g., medium shot + close-up) using the same anchor scene & outfit.

### B. Natural-Language Reference Model Template (Flux Kontext / 即梦 / Built-in `generate_image`)

```text
Keep the exact same character identity, face, eyes, and hairstyle from the reference photo ([Locked Character DNA Anchor]). Change her/his outfit completely to [Detailed New Outfit]. Place the character in [Detailed Scene & Background], [Shot Framing & Composition], [Subtle Pose & Expression]. Atmosphere and lighting: [Lighting, Weather, Atmospheric Elements]. Art style: [Global Style Block]. Vertical 9:16 composition, high detail, clean anatomy, no text or watermarks.
```

---

## 4. Image-to-Video (I2V) Motion Prompt Templates (Phase 4 Output)

Follow the **1+1+1 Micro-Motion Rule** so every shot breathes like a film
frame without breaking character likeness:

1. **1 Camera Move**: e.g., `Slow gentle push-in`, `Subtle leftward camera drift`, `Static shot with slight handheld breathing`.
2. **1 Character Micro-Motion**: e.g., `softly blinks and tilts head slightly toward the camera`, `hair and coat gently sway in the breeze`, `slowly lifts a warm cup / gently touches the glass`.
3. **1 Ambient Effect**: e.g., `fine rain streaks falling outside the window`, `soft snow drifting through warm streetlights`, `delicate white breath vapor rising in cold air`, `warm dust motes floating in golden sunbeams`.

### A. English I2V Template (MiniMax H3 / Seedance / Kling / Vidu)

```text
[Camera Move]. The character [1 Subtle Character Micro-Motion], keeping a calm natural expression with mouth closed. [1–2 Ambient Atmospheric Elements]. Smooth cinematic 24fps anime motion, preserve exact character face, eyes, and illustration style from the first frame, no abrupt movement, no morphing.
```

### B. Chinese I2V Template (海螺 H3 / 即梦 / 可灵)

```text
[缓慢运镜，如：镜头缓慢平稳推进]。画面中的人物[单一微动作，如：微风轻轻吹动长发与衣角，人物轻眨双眼并微微侧头看向镜头，神情柔和安静，嘴唇保持闭合]。环境动态：[如：细雪在暖色路灯下缓缓飘落，空气中呼出淡淡白气]。保持首帧画风与人物五官完全一致，动作轻柔自然，富有电影氛围感，避免大幅度转身或画面形变。
```

---

## 5. Manifest JSON Format for Automated Synthesis (Phase 5 Path A)

When running `scripts/assemble_mv.py`, interleave Track A anchor clips (reusing
different `start` offsets if sliced from a longer clip) with Track B memory
cutaways in `manifest.json`:

```json
{
  "clips": [
    {
      "path": "/path/to/A1_anchor.mp4",
      "start": 0.2,
      "duration": 2.5
    },
    {
      "path": "/path/to/B01_rain_street.mp4",
      "start": 0.3,
      "duration": 2.8
    },
    {
      "path": "/path/to/B02_barbershop.mp4",
      "start": 0.2,
      "duration": 2.5
    },
    {
      "path": "/path/to/A1_anchor.mp4",
      "start": 3.0,
      "duration": 2.2
    }
  ]
}
```
