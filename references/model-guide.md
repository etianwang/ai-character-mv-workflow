# AI Character MV Model Selection Guide

Use this reference during Phases 3, 4, and 5 to help the user pick the right
models based on **style (anime vs. realistic)**, **character consistency
strength**, **budget**, and **cloud vs. local hardware**. If the user asks for
current pricing or newly released versions, supplement this guide with a quick
web search.

---

## 1. Image Generation Models (Character Consistency + Outfit Swapping)

Goal: Preserve facial structure, hairstyle, eyes, and iconic character traits
from a reference photo while freely changing outfits and scenes.

| Model / Platform | Best Style | Character Lock Mechanism | Pros | Watch-outs |
| :--- | :--- | :--- | :--- | :--- |
| **Midjourney Niji 8** | 2D anime, cinematic illustration, nostalgic halation | Built-in anime character consistency & edit workflow + `--sref` style lock | Top-tier anime aesthetic, rich lighting and composition straight out of the box | Paid subscription; prompts work best in concise English |
| **Midjourney V7+** | Cinematic realism, painterly, stylized 2.5D | `--oref` (Omni Reference) + `--ow` weight + `--sref` | Strong artistic coherence across multi-scene sets | Tune `--ow` carefully (too high copies old outfit; moderate keeps face while letting clothes change) |
| **Flux Kontext / Flux + PuLID / IP-Adapter (ComfyUI)** | Realistic, 2.5D, or anime (with LoRA) | Image-conditioned editing (`Kontext`) or face-ID injection (`PuLID`) | High identity preservation, controllable outfit/background replacement, can run locally or via cloud API | Requires workflow setup if self-hosted |
| **即梦 (Jimeng) / 豆包图像 / 可灵图片** | Domestic anime, Guofeng, portrait illustration | Subject/Character reference upload + Chinese natural-language prompts | Native Chinese prompt support, easy web UI, low barrier for domestic users | Specify unified lighting/color keywords explicitly so scenes don't drift in style |
| **Built-in `generate_image` (in this agent)** | Fast multi-style previews & direct reference-guided generation | Pass character photo via `ImagePaths` + `AspectRatio: "9:16"` | Zero external setup; agent can generate and inspect results directly in-chat | Best for rapid storyboarding/previews or direct generation; verify likeness frame by frame |

### Outfit-Swap Consistency Tip
When uploading a character photo that already wears a distinctive outfit:
- Explicitly describe the **new outfit in detail** (silhouette, fabric, color,
  layering) AND avoid mentioning the original outfit's clothing items.
- Keep **only permanent identity traits** in the locked Character DNA block
  (face, eyes, hair, accessories/motifs), never the old clothes.

---

## 2. Image-to-Video (I2V) Models (Making Static Shots Move)

Goal: Turn 10+ high-aesthetic still frames into smooth 2–5s cinematic shots
without melting faces, distorting hands, or shifting art style.

| Model / Platform | Best For | Key Features | Recommended Use in This Workflow |
| :--- | :--- | :--- | :--- |
| **MiniMax H3 (海螺 H3 / Hailuo 3)** | 2D anime & cinematic atmosphere MV | Up to 2K, 5–15s, strong prompt adherence, multi-reference & start/end frame support; also has open-weight / ComfyUI ecosystem | **Primary recommendation** for anime atmosphere MVs with subtle motion, particles (rain/snow/steam), and gentle camera push-ins |
| **Seedance (即梦 / 字节)** | Smooth multi-shot dynamics, anime & realistic | Strong motion aesthetics, clean camera language, good consistency | Great alternative when you want slightly richer camera movement or domestic web workflow |
| **可灵 Kling** | Realistic & stylized characters, controllable motion | Motion brush, start/end frames, strong physical coherence | Excellent for realistic human photos or scenes with deliberate hand/object interactions |
| **Vidu** | 2D anime, subject reference continuity | Strong anime line-art stability and multi-subject reference | Very reliable for classic cel-shaded 2D anime characters |
| **Wan (通义万相开源 / ComfyUI)** | Local GPU / zero-cost self-hosted pipelines | Open weights, rich LoRA & ComfyUI ecosystem | Best if the user has a local high-VRAM GPU or cloud GPU rental and wants full offline control |

### I2V Stability Rules
- Always generate **5s clips** even if you only need **2–3.5s** in the final
  edit—trim off the first few frames if static and the last 1–2s if drift
  begins.
- Keep prompt complexity low: **1 camera move + 1 character micro-motion + 1
  ambient effect**.

---

## 3. Music / BGM & Character Vocal Cover Tools

| Goal | Recommended Stack | Notes |
| :--- | :--- | :--- |
| **Original or Re-arranged BGM / Song** | **Suno** (Cover / Remix / Custom Lyrics + Style tags) | Generate a 30–60s emotional section (e.g., soft piano ballad, acoustic guitar, melancholic anime OST). |
| **Character Voice Cover (AI 角色翻唱)** | **Suno** (generate clean vocal/arrangement) + **Demucs/UVR5** (separate vocal & instrumental) + **RVC / SoVITS** (convert vocal timbre to character voice) -> remix | Standard Bilibili AI character cover workflow; keep reverb/mixing gentle so vocals blend with the backing track. |
| **Pure Instrumental / Atmosphere MV** | **Suno Instrumental** or licensed/original track | Fastest path; sync visual cuts to drum beats, piano phrases, or swells. |

---

## 4. Video Assembly & Editing Tools

| Path | Tool | When to Recommend |
| :--- | :--- | :--- |
| **Automated in VM** | Bundled `scripts/assemble_mv.py` (`FFmpeg`) | User uploads their 10+ clips + BGM (+ optional lyrics) and wants a fast, repeatable automated 9:16 render with subtitles and fade-out. |
| **Desktop / Mobile Manual Polish** | **剪映 (CapCut)** | Easiest for beat-syncing by hand, adding built-in anime fonts, soft glow/halation effects, and quick Bilibili/Douyin export. |
| **Pro Post-Production** | **Premiere Pro / DaVinci Resolve** | Best for fine color grading across batches, optical flow retiming, and film grain/halation consistency. |


---

## 5. Battle-Tested Field Notes & Pitfall Fixes (Updated from Production)

### A. Character Voice Cover (AI 翻唱)
- **Weights.gg is defunct**: For niche/gacha characters without ready models, use **clean game voicelines (10–20s, dry) + `vocalremover.org` + Hugging Face `Plachta/Seed-VC` (V1 Singing tab)**.
- **Seed-VC Singing Gate**: Must switch away from V2 speech tab to **V1** and check **`Use F0 conditioned model`** (`Diffusion Steps: 40–50`, `Length Adjust: 1.0`). Use calm/soft reference voicelines for ballads—avoid shouting battle lines.
- **Warm Mixing Formula (Eliminate AI Dryness)**: Apply a warm downward-tilt EQ (+2.5 dB around 240Hz, -4 dB around 3.2k–5.5kHz) + **1.6s Warm Plate Convolution Reverb (`afir`)** with 22ms pre-delay and high/low-cut wet signal, plus slight mid-cut on the backing track around 1.4kHz.

### B. Mixed-Reality Anime-in-Real-Life Stills (Niji 8)
- **Pure White-Background Reference Trick**: Niji 8's Omni/Character Reference copies pose, framing, and background from the reference image—and **does not support `--ow`**. To prevent pose/background bleed (e.g., all shots sitting or inheriting a theme park), first generate a **100% solid white-background, neutral full-body standing 2D cel-shaded character sheet** as the character reference.
- **Distance & Framing**: Avoid percentage descriptions ("40% of frame"); use explicit photography phrasing (`Wide-angle full-body standing shot visible from head to toe, showing casual sneakers standing firmly on the ground, generous headroom and vast background`).
- **Real-Life Photo Background Without Manual Compositing**: Place a hazy matte mixed-reality reference in `Style reference` and prompt `2D cel-shaded anime character seamlessly integrated into a real photograph, hazy low-contrast faded matte film look, lifted blacks`.

### C. I2V, Lip-Sync & Post-Production Polish
- **Hailuo / MiniMax H3 Modes & Filter Safety**: Always switch from "全能参考" (Multi-ref) to **首帧 / 首尾帧 (First-frame I2V)** and set `9:16`. Avoid words that trigger domestic false-positive filters (`少女`, `坏笑`, `逗弄`, `微醺`, `卧室`, `卫生间`, `裙摆`); use neutral equivalents (`年轻女孩`, `俏皮微笑`, `温馨房间`, `洗漱台`, `衣摆`).
- **Lip-Sync Best Practice**: Never ask I2V models to sing via text. Instead, keep Track B memories candid, and use **即梦 Avatar 2.0 (数字人)** on 1–3 Track A front-facing anchor stills paired with **isolated dry vocals (`.wav`, no backing track)** sliced to exact timestamps.
- **Action Speed & Pacing**: Raw I2V clips often feel slow-motion. Keep lip-synced Track A clips strictly at **`1.0x`**, while speeding up Track B memory clips to **`1.60x–1.75x`** so full 4s gestures finish crisply inside 1.9–2.5s cuts.
- **Per-Shot Color Balancing & Platform-Safe Subtitles**: Grade bright/high-contrast I2V outputs down (`brightness=-0.10, contrast=0.72` + lifted blacks) and boost overly washed-out shots (`contrast=1.18, saturation=1.42`) so all cuts share one matte film tone. Use poetic, non-explicit Chinese lyric translations to avoid Bilibili/Douyin moderation flags, and crop 5–9% to remove corner AI watermarks cleanly.

### D. De-AI Realism & Atmospheric Micro-Details (Never Forget!)
- **Source De-AI in Niji 8**: Enable **`Raw` mode**, lower **Stylize to `30–50`**, and include `flat 2D cel shading, simple clean lineart, minimal hair shading, unpolished candid iPhone snapshot, natural ISO grain, neutral realistic white balance, no glossy highlights` (or run stills through Jimeng's `/ 去除AI感`).
- **Post-Production 35mm Film De-AI Pass (FFmpeg)**: Strip Midjourney's magenta/purple shadow cast toward neutral film green-warm gray (`colorbalance`), add subtle edge softening (`unsharp=5:5:-0.25`), dynamic 35mm film grain (`noise=alls=7:allf=t+u`), and gentle optical vignette (`vignette=PI/6.5`)—always burn subtitles **after** the film pass so text stays razor-sharp.
- **Rosy Blush & Visible Breath Vapor (Must Bake In Before Final Render)**: Never rely on static post overlays for moving faces. Always prompt blush during Niji 8 still generation (`soft rosy blush across cheeks and nose bridge, warm flushed cheeks`), and bake breath vapor across both still generation (`delicate visible white breath vapor puffing from her lips`) and Hailuo H3 I2V motion (`从嘴边缓缓呼出一团清晰可见的白色雾气，在冷空气和路灯下轻轻向上飘散消散`).
