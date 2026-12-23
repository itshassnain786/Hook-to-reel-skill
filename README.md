# Hook to Reel

An agent skill that turns a topic, product, or AI tool into a complete
short-form reel plan: **3 hooks, a timed script, shot list, on-screen text,
AI video prompts for every scene, caption, hashtags, and one clear CTA.**

Built for creators, online sellers, and marketers who post Reels, TikToks,
and YouTube Shorts but get stuck at "what do I say in the first 2 seconds?"

## What you get from one prompt

Give the agent a topic like:

> Plan a 30-second reel about a free AI tool that turns product photos
> into ad videos. Audience: online sellers. Goal: comments.

You get back:

1. The angle and a recommended hook, plus 2 more hook options
2. A timed script table: Time | Voiceover | On-screen text | Visual
3. A shot list you can film with a phone
4. AI video prompts per scene, with character/setting continuity
5. Caption, hashtags, and a CTA matched to your goal
6. A posting checklist: cover text, first comment, reply plan

Every plan is saved as JSON and checked by a validator script, so scenes
are never too long, hooks stay short, and the voiceover fits the length.

See a full worked example: [`examples/ai-tool-reel.md`](examples/ai-tool-reel.md)

## Install

### Claude Code

```bash
git clone https://github.com/itshassnain786/hook-to-reel-skill.git
cp -r hook-to-reel-skill/skills/hook-to-reel ~/.claude/skills/
```

### Codex / other agents that read SKILL.md

Copy the `skills/hook-to-reel` folder into your agent's skills directory,
or point the agent at `skills/hook-to-reel/SKILL.md` and ask it to follow
the workflow.

### No agent? Use the validator on your own plans

```bash
python skills/hook-to-reel/scripts/validate_plan.py examples/ai-tool-reel.json
# Plan is ready to shoot or generate.
```

## How it works

The skill teaches the agent a fixed workflow:

1. Find the audience's problem and the angle
2. Write 3 hooks from different formulas
   ([`references/hook-formulas.md`](skills/hook-to-reel/references/hook-formulas.md))
3. Write scenes of 3-6 seconds, proof before explanation
4. Shot list with safe-zone and cover-frame rules
   ([`references/shot-list.md`](skills/hook-to-reel/references/shot-list.md))
5. AI prompts with continuity, 9:16, and negative prompts
6. Caption with one CTA and honest tool limits
   ([`references/caption-cta.md`](skills/hook-to-reel/references/caption-cta.md))
7. Validate the plan JSON before presenting it

## Honest rules built into the skill

- No fake numbers, fake income, or "guaranteed viral" claims
- The hook must match what the video actually shows
- One CTA per post
- Name the tool's free/paid limit in the caption

## Roadmap

- [ ] Hook scoring based on your past post performance
- [ ] Urdu / Roman Urdu voiceover mode
- [ ] Meta Ads UGC ad variant (hook, problem, proof, offer, CTA)
- [ ] Cover text generator with 3 options per reel

## Contributing

Issues and pull requests are welcome. Especially useful: hook formulas
that worked for you, with the niche and result. See
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

MIT. Use it, fork it, build on it.
