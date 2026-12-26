# ai-character-mv-workflow

An Antigravity custom skill for producing character-consistent AI music videos (MVs) from a single character reference photo, using a **1–3 recurring anchor performance scenes + 10+ multi-scene memory/outfit intercutting** workflow.

## Structure

```text
ai-character-mv-workflow/
├── SKILL.md                        # End-to-end 5-phase human-in-the-loop workflow
├── references/
│   ├── model-guide.md              # Image, I2V, BGM/SVC, and editing tool matrix
│   └── prompt-templates.md         # Character DNA, Track A/B storyboard, image & I2V prompts
└── scripts/
    └── assemble_mv.py              # FFmpeg-based 9:16 MV assembly, BGM muxing & subtitle burn-in
```

## Usage with Antigravity

Copy this directory into your workspace `.agents/skills/ai-character-mv-workflow/` or global `~/.gemini/config/skills/ai-character-mv-workflow/`.
