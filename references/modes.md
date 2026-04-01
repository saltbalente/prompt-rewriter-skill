# Prompt Rewriter Modes

## Modes

### `coding`

Use when the current workspace contains code or the request is part of an iterative software task.

Output bias:

- technical objective first
- real workspace context
- active files or modules
- constraints from prior iterations
- acceptance and verification steps

If `workspace-context.md` exists, prefer its compact summary over re-discovering everything from scratch.

### `correct`

Use when the prompt is already mostly complete and only needs language cleanup.

Output bias:

- preserve structure
- fix grammar
- reduce awkward wording

### `rewrite`

Use when the user wants a better prompt without changing the underlying task.

Output bias:

- stronger framing
- cleaner objective
- clearer constraints

### `summarize`

Use when the input is too long or repetitive.

Output bias:

- preserve objective
- cut repetition
- shorten aggressively without dropping the core ask

### `expand`

Use when the user gives a short or vague idea.

Output bias:

- fill in procedural structure
- add expected output shape
- keep assumptions minimal and visible

### `structure`

Use when the content is disordered.

Output bias:

- split into sections
- clarify sequence
- expose constraints explicitly

### `systematize`

Use when the output should feel like a professional prompt specification.

Suggested sections:

- role
- objective
- context
- constraints
- deliverable
- quality bar

### `translate-style`

Use when the task stays the same but the voice changes.

Examples:

- casual to executive
- generic to technical
- verbose to concise
- neutral to persuasive

## Tones

- `professional`: default business-safe rewrite
- `technical`: higher precision and explicit criteria
- `concise`: shorter and more direct
- `creative`: more expressive, less rigid
- `sales`: persuasive framing with stronger outcomes
- `coding`: explicit steps, inputs, outputs, and constraints

## Language Rule

Keep the dominant source language unless the user explicitly asks for another language or a bilingual result.

## Variant Policy

Return variants only when they help the user choose between materially different forms, such as:

- concise vs detailed
- business vs technical
- general vs high-conversion
