---
name: ai-character-mv-workflow
description: >-
  End-to-end human-in-the-loop workflow for creating character-consistent AI
  music videos / anime atmosphere MVs from a single character reference photo
  using a 1-3 recurring anchor performance scenes + 10+ multi-scene memory/outfit
  intercutting structure. Activate when the user wants to turn a character photo
  into 1-3 anchor scenes and 10+ multi-scene outfit images, animate them with
  image-to-video models, and assemble a final video with BGM and lyrics.
---

# AI Character MV Production Workflow

This skill guides the agent and user step-by-step to produce a cohesive,
character-consistent AI music video (such as a 9:16 vertical anime/cinematic
atmosphere MV) starting from a single character reference photo and at least 10
user-provided storyboard shots (scene + outfit).

Because external image, video, and music models may run outside this
environment, operate as a **Human-in-the-Loop Co-Pilot**: handle analysis,
model selection, prompt engineering, optional preview generation, subtitle
generation, and automated FFmpeg video assembly directly, while handing off
external model generation steps to the user with copy-ready prompts and quality
checklists.

## Core Principles

1. **Preserve Character Identity ("换装不换脸、换景不换人")**: Always inspect the
   uploaded character photo first and lock permanent visual anchors before
   writing any scene prompts.
2. **Anchor + Flashback Intercutting Architecture ("表演线 + 回忆蒙太奇交叉剪辑")**:
   Default to a two-track MV narrative structure unless the user asks otherwise:
   - **Track A — Recurring Anchor / Performance Scenes (`A1`–`A3`, 1 to 3 scenes)**:
     Flexible count of **1–3** "present-time" anchor scenes (e.g., singing,
     solitude, gazing out a window, quiet contemplation) that return
     repeatedly across the song to hold the emotional spine and prevent the MV
     from feeling like a disconnected slideshow.
   - **Track B — Flashback / Memory Outfit Cutaways (`B01`–`B10+`, at least 10
     shots)**: At least **10 distinct scene + outfit shots** representing
     memories, parallel daily-life moments, or lyrical imagery intercut between
     the anchor scenes.
3. **Minimum 10-Shot Flashback Gate**: Always collect **at least 10 flashback /
   multi-scene outfit shots** (plus **1–3 anchor scenes**) from the user before
   generating the full image prompt pack.
4. **Cohesive Aesthetic**: Enforce one unified art style, lighting language,
   color palette, and aspect ratio (default `9:16` vertical) across both Track A
   and Track B (optionally giving Track A and Track B a subtle lighting/color
   temperature contrast—e.g., cooler present vs. warmer nostalgic memory—while
   keeping brushwork consistent).
5. **Anti-Warp Micro-Motion**: For Image-to-Video (I2V), favor subtle cinematic
   camera moves, small character micro-expressions, and ambient particles (rain,
   snow, wind, steam, light bokeh) over fast body turns or forced lip-sync.
6. **Fresh Model Verification**: Consult [model-guide.md](./references/model-guide.md)
   for the baseline model matrix; if the user asks for the newest pricing, free
   quotas, or newly released models, run a quick web search before recommending.

---

## Step-by-Step Workflow

### Phase 0: Kickoff & Asset Intake

Tell the user the 5-stage pipeline briefly and ask for:
1. **Character Reference Photo**: An uploaded image (or local file path) of the
   character.
2. **Target Style & Format** (provide sensible defaults if unspecified):
   - Visual style (e.g., 2D cinematic anime illustration / warm halation film
     anime / 3D / realistic photography)
   - Aspect ratio (default: `9:16` vertical for Bilibili / Douyin / Shorts;
     optional `16:9`)
   - BGM / song mood & approximate duration (default: 30–45s climax chorus)
   - Preferred number of recurring Anchor Scenes (**1 to 3**, flexible based on
     song length and pacing; default suggestion: let the user pick 1, 2, or 3)
3. **Model Preferences** (optional): Free/low-cost vs. top-quality, web cloud
   vs. local ComfyUI.

### Phase 1: Character Analysis & Visual DNA Lock

1. **Inspect the photo**: Use `view_file` on the character image path.
2. **Extract the Character Visual DNA Card** using the template in
   [prompt-templates.md](./references/prompt-templates.md):
   - **Identity Anchors (Locked across all shots)**: Face shape, eye color and
     pupil motifs, hair color/length/hairstyle, bangs, build/age impression,
     signature accessories/props/mascots (e.g., hairpins, companion spirits).
   - **Variable Slots (Changed per shot)**: Outfit/clothing, pose, expression,
     location/background, weather/lighting.
   - **Canonical English & Chinese Character Tag Block**: A reusable character
     descriptor block that will be injected verbatim into every shot prompt.
3. **Confirm with the user**: Present the Character Visual DNA Card and verify
   no key trait was missed or misread before moving on.

### Phase 2: Collect Anchor Scenes (1–3) & Flashback Shots (≥ 10)

1. **Request Both Narrative Tracks**:
   - **Track A — 常驻主场景 / 表演线 (1–3 个，不固定数量)**: Ask the user to
     choose **1, 2, or 3** recurring "present-time" anchor scenes (scene +
     fixed anchor outfit + mood, e.g., sitting in a quiet dimly lit room,
     singing under soft stage/window light, or walking alone at dusk). Note that
     each anchor scene can be reused multiple times (either by trimming
     different moments of a longer clip or generating 2 framing angles like
     medium + close-up for the same anchor scene).
   - **Track B — 回忆/换装碎片分镜 (至少 10 个)**: Ask the user to provide
     **at least 10 shots**, where each shot specifies:
     - **Scene / Environment (场景)** (e.g., rainy night neon street, vintage
       barbershop, snowy overpass, sunlit patio)
     - **Outfit (服装)** (e.g., beige trench coat, white puffer jacket & knit
       beanie, plaid overshirt)
     - *(Optional)* Mood, prop/action, or matched lyric line.
2. **Enforce Gates**:
   - Verify Track A has **1–3 anchor scenes** (unless the user explicitly opts
     out of anchor scenes and wants pure montage).
   - Verify Track B has **at least 10 shots**. If fewer than 10 are given,
     clearly state how many are missing and ask the user to supply the remaining
     shots (you may offer optional inspiration suggestions to help them fill the
     gap, but wait for their confirmation).
3. **Build the Master Storyboard & Intercutting Plan**:
   - Organize Track A (`A1`..`A3`) and Track B (`B01`..`B10+`) using the
     templates in [prompt-templates.md](./references/prompt-templates.md),
     specifying framing variety (close-up / medium / wide), lighting/mood,
     reserved dynamic elements, clip duration (2.0–4.0s), and matched lyrics.
   - Draft an **Intercutting Sequence (交叉剪辑编排)** showing how Track A
     anchors return between bursts of Track B memory shots (e.g., `A1 → B01 →
     B02 → A1/A2 → B03 → B04 → B05 → A2/A3 → ... → A1` fade-out) so the rhythm
     builds toward the musical climax.
   - Lock the **Global Style Block** (art style, color palette, optional subtle
     present-vs-memory color grading distinction, lens/film feel, negative
     constraints).

### Phase 3: Model Selection & Multi-Scene Image Generation

1. **Recommend Image Models**: Use [model-guide.md](./references/model-guide.md)
   to recommend 2–3 best-fit options for retaining character likeness while
   changing outfits (e.g., **Midjourney Niji 8**, **Flux Kontext / PuLID**,
   **即梦 / Nano Banana**, or **built-in `generate_image`** with the user's
   photo passed via `ImagePaths` for quick direct generation/previews).
2. **Confirm Target Image Model** with the user (so prompt syntax matches the
   exact tool).
3. **Generate the Full Image Prompt Pack (Track A Anchors + Track B 10+ Shots)**:
   - Follow the model-specific templates in
     [prompt-templates.md](./references/prompt-templates.md).
   - **Track A (`A1`–`A3`)**: Output prompts for each recurring anchor scene.
     If an anchor scene will appear 3+ times in the edit, optionally provide a
     paired framing variation (e.g., `A1-a` medium shot & `A1-b` close-up in the
     exact same location and outfit) so returning to the anchor feels cinematic
     rather than repetitive.
   - **Track B (`B01`–`B10+`)**: Output model-ready prompts for every flashback
     shot, embedding the locked Character DNA + shot-specific Outfit + Scene +
     Composition + Global Style Block + model flags (`--ar 9:16`, `--sref`,
     `--oref`/`--cref` or Niji 8 character consistency instructions).
   - Include a **Reference Setup Note** explaining how to attach the character
     photo so the face stays locked while outfits swap cleanly.
4. **Execution & Consistency Review**:
   - **If using built-in `generate_image`**: Generate shots in batches passing
     `ImagePaths: [<character_photo_path>]` and the target `AspectRatio`. Inspect
     generated images with `view_file` to verify character likeness, outfit
     accuracy, and anatomical cleanliness; regenerate any flawed shot.
   - **If using an external model**: Give the user a quick QC checklist (check
     face likeness, eyes, hands, no extra limbs, clean composition with space
     for motion) and wait for them to report back or upload images they want
     reviewed before moving to video prompts.

### Phase 4: Image-to-Video (I2V) Animation Prompts & Guidance

1. **Recommend Video Models**: Use [model-guide.md](./references/model-guide.md)
   to recommend top I2V models suited to the chosen visual style (e.g.,
   **MiniMax H3 / 海螺 H3**, **Seedance**, **可灵 Kling**, **Vidu**, or local
   **Wan / ComfyUI**). Confirm which model the user will use.
2. **Generate the Full I2V Motion Prompt Pack (Track A + Track B)**:
   - Pair each prompt 1-to-1 with every Track A anchor image and Track B memory
     image using the I2V template in
     [prompt-templates.md](./references/prompt-templates.md).
   - Apply the **1+1+1 Micro-Motion Rule** per shot:
     - **1 Camera Move**: Slow push-in, gentle pan/drift, or static breathing
       shot.
     - **1 Character Micro-Motion**: Gentle head tilt, blinking, soft smile,
       hair/clothing sway, or slow single-prop interaction.
     - **1 Environmental Dynamic**: Falling rain/snow, rising steam/breath
       vapor, floating dust motes, flickering warm light, moving clouds/water.
   - **Anchor Scene Tip**: For Track A (`A1`–`A3`), recommend generating
     slightly longer clips (e.g., 5–10s in MiniMax H3) or 2 camera angles so the
     editor can cut back to fresh non-identical moments of the same anchor scene
     throughout the song. Avoid forced lip-sync unless the user explicitly asks
     for singing lip-sync.
   - Specify recommended generation settings (typically 5s for Track B cutaways,
     keeping the cleanest 2–3.5s segment during editing).
3. **Wait for User Handoff**: Guide the user to generate the video clips and
   screen out warped tails.

### Phase 5: Audio, Subtitles & Final Video Synthesis

1. **BGM / Audio Guidance** (if the user does not already have a track):
   - Provide Suno / AI music style tags, lyric structure, or AI character vocal
     cover workflow (Suno + RVC/SoVITS) from
     [model-guide.md](./references/model-guide.md).
2. **Finalize the Intercutting Timeline**:
   - Interleave Track A anchor segments (`A1`–`A3`) with Track B memory cuts
     (`B01`–`B10+`) according to the song's structure:
     - **Verse / Opening**: Establish Anchor `A1` → cut to 2–3 slower memory
       shots (`B01`–`B03`).
     - **Pre-Chorus / Build**: Return to Anchor (`A1` or `A2`) → tighten cut
       rhythm across 3–4 memory shots (`B04`–`B07`).
     - **Chorus / Climax**: Brief emotional return to Anchor (`A2` or `A3`) →
       rapid lyrical-imagery memory montage (`B08`–`B10+`) synced to peak lyrics.
     - **Outro**: Return to Anchor `A1` (or final poetic memory frame) with a
       clean fade-to-black over the closing lyric.
3. **Choose Synthesis Path**:
   - **Path A — Automated Assembly in This Environment**:
     When the user provides their generated video clips (Track A + Track B), BGM
     audio file, and optional lyrics:
     1. Build a `manifest.json` encoding the interleaved `A`/`B` edit sequence
        (reusing Track A clips at different `start` offsets if an anchor clip is
        sliced across multiple returns).
     2. Generate a timed `.srt` subtitle file aligned to the lyrics and shot
        cuts (if lyrics are provided).
     3. Run the bundled assembly script:
        `python3 scripts/assemble_mv.py --manifest manifest.json --audio bgm.mp3 --output final_mv.mp4 [--srt lyrics.srt] [--width 1080 --height 1920] [--fade-out 1.2]`
     4. Verify output integrity (`ffprobe` duration/resolution/audio stream +
        spot-check extracted frames with `view_file`).
   - **Path B — External Editor Assembly (剪映 / CapCut / Premiere / DaVinci)**:
     Provide:
     1. The **Intercutting Timeline & Beat-Cut Sheet** (`A`/`B` exact sequence,
        trim windows, cut timestamps matched to lyrics).
     2. A ready-to-import `.srt` lyric file (if lyrics are provided).
     3. Practical polish checklist (subtle unified LUT/halation/film grain,
        optional gentle cool-vs-warm split between Track A present and Track B
        memories, small clean centered white subtitles, 1–1.5s fade-to-black
        ending, 1080p/2K 24fps or 30fps export).

---

## Bundled Resources

- [Model Selection & Comparison Guide](./references/model-guide.md) — Current
  image, I2V video, audio/vocal cover, and editing tools with strengths,
  consistency features, and selection criteria.
- [Prompt Templates & Storyboard Formats](./references/prompt-templates.md) —
  Character DNA Card, multi-model image prompt templates, 1+1+1 I2V motion
  prompt templates, and storyboard table schema.
- [MV Assembly Script](./scripts/assemble_mv.py) — FFmpeg-based Python script
  to trim, scale/crop to 9:16 (or custom aspect), concatenate 10+ clips, mux
  BGM audio, burn in Chinese/English subtitles, and apply fade-to-black outro.
