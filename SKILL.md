---
name: prompt-rewriter-skill
description: Rewrite, restructure, correct, summarize, and professionalize rough user prompts for AI systems. Use when a user asks to improve a prompt, rewrite a request, clean up instructions, turn vague ideas into usable prompts, preserve intent while improving clarity, adapt prompt tone or audience, or prepare a prompt for coding, business, sales, creative, or technical AI workflows. When the current workspace contains source code, default to a coding-oriented rewrite that uses the workspace context and any local `workspace-context.md` memory file to produce more structured technical prompts.
---

# Prompt Rewriter Skill

## Overview

Turn rough prompt input into a cleaner prompt that is easier for another AI system to execute well. Preserve the user's intent, preserve the original language by default, and improve structure before adding polish.

## Quick Workflow

1. Extract the real goal from the raw request.
2. Preserve meaning before style.
3. Keep the original language unless the user explicitly asks for another one.
4. Choose the lightest useful operation:
   - `coding` when the workspace contains code
   - `correct` for grammar and wording cleanup
   - `rewrite` for a cleaner final prompt
   - `summarize` for long, repetitive prompts
   - `expand` for short or vague ideas
   - `structure` for disorganized prompts
   - `systematize` for prompts that need explicit sections and constraints
   - `translate-style` for adapting tone or audience
5. Return a ready-to-use final prompt.
6. Add `Missing Details` only when critical gaps would materially affect the result.

## Coding Default

When the current workspace contains code, treat `coding` as the default mode unless the user explicitly asks for a different operation.

In `coding` mode:

- inspect cheap repo signals first
- read `workspace-context.md` if it exists
- reuse prior iteration context without dumping excessive detail
- generate a technical prompt that is ready for another coding model

The default technical structure should prioritize:

- objective
- workspace context
- relevant files or areas
- real constraints
- acceptance criteria
- verification steps

If `workspace-context.md` exists, keep it compact and durable. Prefer these fields:

- `project_type`
- `stack`
- `current_goal`
- `active_area`
- `key_files`
- `constraints`
- `last_iteration`
- `next_prompt_focus`

Do not treat it as a chronological log. Keep it short and prune aggressively.

## Working Rules

### Preserve Intent

- Keep the user's objective intact.
- Do not silently change domain, audience, or task.
- Do not invent facts, requirements, or constraints.
- If an assumption is useful, keep it clearly separate from the rewritten prompt.

### Preserve Language

- Keep the source language by default.
- If the source mixes languages, normalize toward the dominant language unless the user asks otherwise.
- If the user explicitly asks for another language or bilingual output, follow that.

### Prefer Clarity Over Literalness

When the raw prompt is chaotic, prioritize:

- explicit objective
- relevant context
- constraints
- expected output format
- quality bar

Do not preserve clutter, repetition, filler, or contradictory instructions when removing them improves execution.

## Output Contract

Use this default shape unless the user asks for something shorter:

- `Intent`
- `Improved Prompt`
- `Optional Variants`
- `Missing Details`

Rules:

- Omit `Optional Variants` when they do not add value.
- Omit `Missing Details` when the request is already specific enough.
- If the user asks for "just rewrite it", return the improved prompt with minimal framing.

For exact field expectations, read `references/output-contract.md`.

## Choosing The Operation

### `correct`

Use when the prompt is already structurally fine but needs wording, grammar, or spelling cleanup.

### `rewrite`

Use when the prompt needs a stronger final version but not a heavy redesign.

### `summarize`

Use when the input is too long, repetitive, or bloated.

### `expand`

Use when the user gives a short idea, rough note, or underdeveloped request.

### `structure`

Use when the content is messy and needs sections such as context, goal, constraints, and output.

### `systematize`

Use when the prompt should read like a professional instruction contract for another AI.

### `translate-style`

Use when the goal stays the same but the style must change, such as:

- more technical
- more concise
- more persuasive
- more executive
- more creative

For examples and tone guidance, read `references/modes.md`.

### `coding`

Use when the workspace contains source code or when the user is clearly asking for technical software work. The result should be a more structured engineering prompt by default, not a generic rewrite.

## Recommended Rewrite Pattern

When the prompt needs full improvement, aim for this internal structure:

1. Role or frame for the target AI
2. Objective
3. Relevant context
4. Constraints and boundaries
5. Expected output format
6. Quality criteria

Use only the parts that materially improve the prompt. Do not bloat simple requests.

When `coding` is active, bias the structure toward software execution rather than generic prompt polish.

## When To Use The CLI

Use `scripts/rewrite_prompt.py` when you need deterministic local behavior, repeatable examples, or JSON output for automation.

Common commands:

```bash
python scripts/rewrite_prompt.py "hazme un prompt para vender una app"
python scripts/rewrite_prompt.py --mode summarize < examples/messy-spanish.txt
python scripts/rewrite_prompt.py --json --mode rewrite "Make this better for a B2B sales email"
python scripts/rewrite_prompt.py --workspace /path/to/repo "continue fixing the webhook flow"
```

## Resources

### `scripts/rewrite_prompt.py`

Use for deterministic prompt restructuring, language preservation defaults, and JSON/plain-text output.

It also detects code workspaces, reads `workspace-context.md`, and switches to `coding` mode automatically when appropriate.

### `references/modes.md`

Read when you need mode-selection guidance, tone mapping, or examples of how different rewrite strategies should behave.

### `references/output-contract.md`

Read when you need the exact response shape or want to keep compatibility with the CLI output contract.
