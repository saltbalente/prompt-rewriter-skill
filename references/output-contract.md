# Output Contract

## Plain Text Mode

Default shape:

```text
Mode: <mode>
Language: <language>
Intent: <short intent summary>
Improved Prompt:
<final prompt>
Optional Variants:
- <label>: <variant prompt>
Missing Details:
- <gap>
```

Rules:

- `Optional Variants` is optional.
- `Missing Details` is optional.
- If the user requests minimal output, the caller may omit framing and return only the final rewritten prompt.

## JSON Mode

Required top-level keys:

- `mode`
- `language`
- `intent`
- `improved_prompt`
- `optional_variants`
- `missing_details`

Optional top-level keys in coding-aware runs:

- `workspace_stack`
- `workspace_context`

Suggested shape:

```json
{
  "mode": "rewrite",
  "language": "es",
  "intent": "rewrite una solicitud sobre: ...",
  "improved_prompt": "Actua como un especialista...",
  "optional_variants": [
    {
      "label": "concise",
      "prompt": "..."
    }
  ],
  "missing_details": [
    "Falta definir el objetivo principal."
  ]
}
```

Compatibility rule:

Keep these keys stable across revisions unless a versioned contract is introduced later.

In `coding` mode, `workspace_stack` should stay compact and `workspace_context` should remain a short summary rather than a full workspace dump.
