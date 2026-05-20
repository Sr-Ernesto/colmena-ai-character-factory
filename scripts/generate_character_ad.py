#!/usr/bin/env python3
"""
🎭 Colmena AI Character Factory — Batch Ad Generator

Genera un lote completo de anuncios para Meta Ads a partir de un brief JSON.
Pipeline: personaje → prompts NanoBanana → imágenes → copy Mohatnsr → CSV Meta Ads.

Uso:
    python generate_character_ad.py --brief templates/character-brief.json
    python generate_character_ad.py --brief sensei.json --output ./campaña-s1
    python generate_character_ad.py --brief sensei.json --dry-run  # Solo prompts, sin generar imágenes

Dependencias:
    pip install google-genai pandas

Variables de entorno:
    GEMINI_API_KEY  — API key de Gemini (NanoBanana Pro)
"""

import argparse
import base64
import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# ── Config ──────────────────────────────────────────────
SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = Path.cwd() / "character-output"
GEMINI_MODEL = "gemini-2.5-flash-preview"  # NanoBanana Pro


def load_brief(path: str) -> dict:
    """Cargar y validar character brief JSON."""
    with open(path) as f:
        brief = json.load(f)

    required = ["identity", "appearance", "environment", "prompts"]
    for field in required:
        if field not in brief:
            raise ValueError(f"Brief inválido: falta campo '{field}'")
    return brief


def build_prompts(brief: dict) -> dict[str, str]:
    """Construir 3 prompts NanoBanana a partir del brief."""
    anchor = brief["prompts"]["anchor"]
    lighting = brief["prompts"]["lighting"]
    camera = brief["prompts"]["camera_language"]

    variations = {
        "closeup": (
            f"photorealistic candid photo of {anchor}, "
            f"{lighting}, "
            f"{brief['prompts']['variation_closeup']}, "
            f"{camera}"
        ),
        "medium": (
            f"realistic documentary photo of {anchor}, "
            f"{lighting}, "
            f"{brief['prompts']['variation_medium']}, "
            f"shot at medium with 50mm lens feel, documentary lifestyle photo, natural tones"
        ),
        "context": (
            f"photorealistic environmental photo of {anchor}, "
            f"{lighting}, "
            f"{brief['prompts']['variation_context']}, "
            f"shot at medium-full with 35mm documentary feel, natural tones"
        ),
    }
    return variations


def generate_image(prompt: str, api_key: str) -> Optional[bytes]:
    """Generar imagen con Gemini NanoBanana Pro. Retorna bytes de la imagen."""
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config={"response_modalities": ["IMAGE", "TEXT"]},
        )
        for part in response.candidates[0].content.parts:
            if hasattr(part, "inline_data") and part.inline_data:
                return part.inline_data.data
        return None
    except ImportError:
        print("⚠️  google-genai no instalado. Instalá con: pip install google-genai")
        return None
    except Exception as e:
        print(f"❌ Error generando imagen: {e}")
        return None


def generate_copy(brief: dict, variation: str) -> dict[str, str]:
    """Generar copy Mohatnsr TOF con la voz del personaje."""
    name = brief["identity"]["name"]
    hooks = brief.get("hooks", {})
    primary = hooks.get("primary", f"Soy {name} y esto es lo que aprendí...")
    alternatives = hooks.get("alternatives", [])

    copies = {
        "closeup": {
            "primary_text": (
                f"{primary}\n\n"
                f"Por años pensé que era normal despertar con dolor. "
                f"Hasta que descubrí lo que realmente estaba pasando en mi cuerpo.\n\n"
                f"No son pastillas. No son inyecciones. Es algo mucho más simple.\n\n"
                f"Guardá esto para mañana. 🤚"
            ),
            "headline": "Guardá esto para mañana",
            "hook_used": primary,
        },
        "medium": {
            "primary_text": (
                f"{alternatives[0] if alternatives else primary}\n\n"
                f"Hay 3 cosas que nadie te dice sobre el dolor de articulaciones. "
                f"Yo las aprendí después de 40 años tratando esto.\n\n"
                f"La número 3 cambió mi vida.\n\n"
                f"Comentá 'INFO' si querés saber más. 👇"
            ),
            "headline": "Comentá INFO para saber más",
            "hook_used": alternatives[0] if alternatives else primary,
        },
        "context": {
            "primary_text": (
                f"{alternatives[1] if len(alternatives) > 1 else primary}\n\n"
                f"En mi {brief['environment']['primary_location']} aprendí una lección "
                f"que ningún médico me enseñó en 40 años.\n\n"
                f"El cuerpo no se desgasta. El cuerpo se adapta. "
                f"Pero hay que saber cómo ayudarlo.\n\n"
                f"Escribí 'QUIERO' y te cuento más. 🏯"
            ),
            "headline": "Escribí QUIERO para saber más",
            "hook_used": alternatives[1] if len(alternatives) > 1 else primary,
        },
    }
    return copies.get(variation, copies["closeup"])


def export_csv(rows: list[dict], output_dir: Path, brief_id: str) -> Path:
    """Exportar CSV listo para Meta Ads."""
    csv_path = output_dir / f"{brief_id}-meta-ads.csv"
    fieldnames = [
        "ad_name", "creative_type", "image_path", "primary_text",
        "headline", "cta", "audience", "funnel_stage"
    ]
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path


def build_manifest(brief: dict, variations: list[str], image_paths: dict, copies: dict, output_dir: Path) -> dict:
    """Construir manifiesto de salida con todo el lote."""
    name = brief["identity"]["name"]
    manifest = {
        "generated_at": datetime.now().isoformat(),
        "pipeline_version": "1.0.0",
        "character": brief["identity"],
        "variations": {},
    }
    for var in variations:
        manifest["variations"][var] = {
            "prompt": build_prompts(brief)[var],
            "image": str(image_paths.get(var, "")),
            "copy": copies.get(var, {}),
            "ad_name": f"{brief['identity']['name'].lower().replace(' ', '-')}-{var}",
        }
    return manifest


def main():
    parser = argparse.ArgumentParser(
        description="🎭 Colmena AI Character Factory — Batch Ad Generator"
    )
    parser.add_argument("--brief", required=True, help="Ruta al character brief JSON")
    parser.add_argument("--output", default=None, help="Directorio de salida")
    parser.add_argument("--dry-run", action="store_true", help="Solo generar prompts, sin imágenes")
    parser.add_argument("--api-key", default=None, help="Gemini API key (o usar GEMINI_API_KEY env)")
    args = parser.parse_args()

    # ── Cargar brief ──
    brief = load_brief(args.brief)
    brief_id = brief.get("character_id", Path(args.brief).stem)
    name = brief["identity"]["name"]
    print(f"🎭 {name} — {brief['identity']['role']}")
    print(f"   Arquetipo #{brief['identity']['archetype_number']} | {brief['identity']['niche']}")

    # ── Setup output ──
    output_dir = Path(args.output) if args.output else DEFAULT_OUTPUT / brief_id
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"📁 Output: {output_dir}")

    # ── Generar prompts ──
    prompts = build_prompts(brief)
    variations = ["closeup", "medium", "context"]
    print("\n🧬 PROMPTS NANOBANANA:")
    for var in variations:
        print(f"\n── {var.upper()} ──")
        print(prompts[var][:200] + "...")

    # ── Dry run ──
    if args.dry_run:
        print("\n✅ Dry run completado. No se generaron imágenes.")
        # Guardar prompts en archivo
        prompts_path = output_dir / f"{brief_id}-prompts.json"
        with open(prompts_path, "w") as f:
            json.dump(prompts, f, indent=2, ensure_ascii=False)
        print(f"   Prompts guardados en: {prompts_path}")
        return

    # ── Generar imágenes ──
    api_key = args.api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("⚠️  No se encontró GEMINI_API_KEY. Usando modo dry-run.")
        print("   Exportá GEMINI_API_KEY o pasá --api-key para generar imágenes.")
        return

    image_paths = {}
    print("\n🖼️  GENERANDO IMÁGENES:")
    for var in variations:
        print(f"   ⏳ {var}...", end=" ", flush=True)
        img_bytes = generate_image(prompts[var], api_key)
        if img_bytes:
            img_path = output_dir / f"{brief_id}-{var}.jpg"
            with open(img_path, "wb") as f:
                f.write(img_bytes)
            image_paths[var] = str(img_path)
            size_kb = len(img_bytes) / 1024
            print(f"✅ {size_kb:.0f} KB")
        else:
            print("❌ falló")
            image_paths[var] = ""

    # ── Generar copies ──
    copies = {}
    print("\n📝 COPIES MOHATNSR (TOF):")
    for var in variations:
        copy = generate_copy(brief, var)
        copies[var] = copy
        print(f"\n── {var.upper()} ──")
        print(f"   Hook: {copy['hook_used'][:80]}...")
        print(f"   Headline: {copy['headline']}")

    # ── Exportar CSV ──
    audience = brief.get("audience", {})
    age = audience.get("age_range", "55-75")
    geos = ", ".join(audience.get("geo", ["CO", "MX"]))
    audience_str = f"Lookalike 3% | {age} | {geos}"

    csv_rows = []
    for var in variations:
        csv_rows.append({
            "ad_name": f"{brief_id}-{var}",
            "creative_type": "IMAGE",
            "image_path": image_paths.get(var, ""),
            "primary_text": copies[var]["primary_text"],
            "headline": copies[var]["headline"],
            "cta": "",
            "audience": audience_str,
            "funnel_stage": "TOF",
        })

    csv_path = export_csv(csv_rows, output_dir, brief_id)
    print(f"\n📊 CSV Meta Ads: {csv_path}")

    # ── Guardar manifiesto ──
    manifest = build_manifest(brief, variations, image_paths, copies, output_dir)
    manifest_path = output_dir / f"{brief_id}-manifest.json"
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"📋 Manifiesto: {manifest_path}")

    # ── Resumen ──
    generated = sum(1 for p in image_paths.values() if p)
    print(f"\n✅ LOTE COMPLETO: {generated}/3 imágenes, 3 copies, 1 CSV")
    print(f"   Personaje: {name}")
    print(f"   Funnel: TOF → Mohatnsr")
    print(f"   Listo para subir a Meta Ads.")


if __name__ == "__main__":
    main()
