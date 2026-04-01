#!/usr/bin/env python3
import argparse
import json
import re
import sys


SUPPORTED_MODES = {
    "rewrite",
    "correct",
    "summarize",
    "expand",
    "structure",
    "systematize",
    "translate-style",
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Rewrite and structure prompts for AI workflows."
    )
    parser.add_argument("prompt", nargs="?", help="Prompt text to transform.")
    parser.add_argument("--mode", choices=sorted(SUPPORTED_MODES))
    parser.add_argument("--tone", default="professional")
    parser.add_argument("--audience", default="")
    parser.add_argument("--format", dest="output_format", default="ready-to-use")
    parser.add_argument("--lang", choices=["es", "en"])
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--json", action="store_true", dest="json_output")
    return parser.parse_args()


def read_prompt(positional_prompt):
    if positional_prompt:
        return positional_prompt
    if not sys.stdin.isatty():
        stdin_text = sys.stdin.read()
        if normalize_text(stdin_text):
            return stdin_text
        raise SystemExit("No prompt text provided.")
    raise SystemExit("No prompt text provided.")


def normalize_text(text):
    return re.sub(r"\s+", " ", text).strip()


def detect_language(text):
    lowered = text.lower()
    if re.search(r"[áéíóúñ¿¡]", lowered):
        return "es"
    spanish_markers = [
        " el ",
        " la ",
        " para ",
        " necesito ",
        " quiero ",
        " haz ",
        " una ",
        " un ",
        " con ",
        " y ",
        " propuesta",
        "objetivo",
        "mejorar",
    ]
    english_markers = [
        " the ",
        " and ",
        " for ",
        " make ",
        " prompt ",
        " technical ",
        " investor ",
        " pitch ",
        " fix ",
        " this ",
    ]
    padded = f" {lowered} "
    spanish_score = sum(1 for marker in spanish_markers if marker in padded)
    english_score = sum(1 for marker in english_markers if marker in padded)
    if english_score > spanish_score:
        return "en"
    if spanish_score > english_score:
        return "es"
    return "en"


def infer_mode(text):
    lowered = text.lower()
    if len(text) > 240:
        return "summarize"
    if any(token in lowered for token in ["resume", "summarize", "resumir"]):
        return "summarize"
    if any(token in lowered for token in ["corrige", "correct", "fix grammar"]):
        return "correct"
    if any(token in lowered for token in ["fix this", "fix prompt", "improve wording"]):
        return "correct"
    if any(token in lowered for token in ["estructura", "structure", "organiza"]):
        return "structure"
    if any(token in lowered for token in ["expande", "expand"]):
        return "expand"
    return "rewrite"


def build_intent(text, language, mode):
    clean = text.strip(" .")
    words = clean.split()
    snippet = " ".join(words[:14])
    if len(words) > 14:
        snippet += "..."
    if language == "es":
        return f"{mode} una solicitud sobre: {snippet}"
    return f"{mode} a request about: {snippet}"


def detect_missing_details(text, language):
    lowered = text.lower()
    issues = []
    if len(text.split()) <= 4:
        issues.append(
            "Falta definir el objetivo principal." if language == "es" else "Primary goal is missing."
        )
    if not any(token in lowered for token in ["para", "to", "audiencia", "audience"]):
        issues.append(
            "Falta indicar la audiencia o destinatario."
            if language == "es"
            else "Target audience is missing."
        )
    if not any(token in lowered for token in ["formato", "format", "entrega", "output"]):
        issues.append(
            "Falta definir el formato de salida esperado."
            if language == "es"
            else "Expected output format is missing."
        )
    return issues


def build_improved_prompt(text, mode, tone, audience, output_format, language, strict):
    audience_line = audience or (
        "la audiencia adecuada" if language == "es" else "the right audience"
    )
    style_line = tone
    strict_line = (
        "No añadas supuestos no confirmados." if language == "es" else "Do not add unconfirmed assumptions."
    )
    if not strict:
        strict_line = (
            "Si falta contexto crítico, enumera las lagunas al final sin bloquear la entrega."
            if language == "es"
            else "If critical context is missing, list the gaps at the end without blocking delivery."
        )

    if language == "es":
        templates = {
            "rewrite": (
                "Actua como un especialista en prompts.\n"
                f"Reescribe la siguiente solicitud en tono {style_line} para {audience_line}.\n"
                f"Objetivo: entregar un prompt final en formato {output_format}.\n"
                f"Solicitud base: {text}\n"
                "Estructura la respuesta con contexto, objetivo, restricciones y salida esperada.\n"
                f"{strict_line}"
            ),
            "correct": (
                "Corrige y mejora este prompt sin cambiar su intención.\n"
                f"Texto base: {text}\n"
                "Devuelve una versión más clara, gramaticalmente correcta y lista para usar."
            ),
            "summarize": (
                "Resume y depura la siguiente solicitud para convertirla en un prompt breve y accionable.\n"
                f"Texto base: {text}\n"
                "Conserva la intención principal y elimina repeticiones."
            ),
            "expand": (
                "Convierte esta idea breve en un prompt completo y profesional.\n"
                f"Idea base: {text}\n"
                "Incluye contexto, tarea, criterios de calidad y formato de salida."
            ),
            "structure": (
                "Reorganiza la siguiente solicitud en secciones claras.\n"
                f"Texto base: {text}\n"
                "Usa: contexto, objetivo, restricciones, tono y salida esperada."
            ),
            "systematize": (
                "Transforma la siguiente solicitud en un contrato de prompt profesional.\n"
                f"Texto base: {text}\n"
                "Usa campos explícitos para rol, objetivo, entradas, restricciones y formato final."
            ),
            "translate-style": (
                "Adapta el estilo de este prompt sin cambiar su objetivo.\n"
                f"Texto base: {text}\n"
                f"Estilo objetivo: {style_line}."
            ),
        }
    else:
        templates = {
            "rewrite": (
                "Act as a prompt specialist.\n"
                f"Rewrite the following request in a {style_line} tone for {audience_line}.\n"
                f"Goal: deliver a final prompt in {output_format} format.\n"
                f"Base request: {text}\n"
                "Structure the result with context, objective, constraints, and expected output.\n"
                f"{strict_line}"
            ),
            "correct": (
                "Correct and improve this prompt without changing its intent.\n"
                f"Base text: {text}\n"
                "Return a cleaner, grammatically correct, ready-to-use version."
            ),
            "summarize": (
                "Summarize and clean the following request into a concise actionable prompt.\n"
                f"Base text: {text}\n"
                "Preserve the main intent and remove repetition."
            ),
            "expand": (
                "Turn this short idea into a complete professional prompt.\n"
                f"Base idea: {text}\n"
                "Include context, task, quality criteria, and output format."
            ),
            "structure": (
                "Reorganize the following request into clear sections.\n"
                f"Base text: {text}\n"
                "Use: context, objective, constraints, tone, and expected output."
            ),
            "systematize": (
                "Transform the following request into a professional prompt contract.\n"
                f"Base text: {text}\n"
                "Use explicit fields for role, objective, inputs, constraints, and final format."
            ),
            "translate-style": (
                "Adapt the style of this prompt without changing its goal.\n"
                f"Base text: {text}\n"
                f"Target style: {style_line}."
            ),
        }
    return templates[mode]


def build_optional_variants(text, language):
    if language == "es":
        return [
            {"label": "concise", "prompt": f"Reescribe esto en una version mas breve: {text}"},
            {
                "label": "technical",
                "prompt": f"Reescribe esto con mayor precision tecnica y criterios verificables: {text}",
            },
        ]
    return [
        {"label": "concise", "prompt": f"Rewrite this in a shorter version: {text}"},
        {
            "label": "technical",
            "prompt": f"Rewrite this with higher technical precision and verifiable criteria: {text}",
        },
    ]


def render_text(payload):
    lines = [
        f"Mode: {payload['mode']}",
        f"Language: {payload['language']}",
        f"Intent: {payload['intent']}",
        "Improved Prompt:",
        payload["improved_prompt"],
    ]
    if payload["optional_variants"]:
        lines.append("Optional Variants:")
        for variant in payload["optional_variants"]:
            lines.append(f"- {variant['label']}: {variant['prompt']}")
    if payload["missing_details"]:
        lines.append("Missing Details:")
        for item in payload["missing_details"]:
            lines.append(f"- {item}")
    return "\n".join(lines)


def main():
    args = parse_args()
    raw_text = read_prompt(args.prompt)
    text = normalize_text(raw_text)
    language = args.lang or detect_language(text)
    mode = args.mode or infer_mode(text)
    payload = {
        "mode": mode,
        "language": language,
        "intent": build_intent(text, language, mode),
        "improved_prompt": build_improved_prompt(
            text,
            mode,
            args.tone,
            args.audience,
            args.output_format,
            language,
            args.strict,
        ),
        "optional_variants": build_optional_variants(text, language),
        "missing_details": detect_missing_details(text, language),
    }

    if args.json_output:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    print(render_text(payload))


if __name__ == "__main__":
    main()
