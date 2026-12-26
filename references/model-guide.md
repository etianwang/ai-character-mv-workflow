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
