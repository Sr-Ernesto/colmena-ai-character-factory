#!/usr/bin/env python3
"""
🎭 Colmena AI Character Factory — Batch Ad Generator v2.0

Pipeline completo: brief JSON → 3 imágenes (NanoBanana) + video (Higgsfield MCP) + copies Mohatnsr → CSV Meta Ads.

Uso:
    # Solo imágenes (NanoBanana)
    python generate_character_ad.py --brief templates/character-brief.json

    # Imágenes + video (Higgsfield MCP)
    python generate_character_ad.py --brief sensei.json --with-video

    # Solo prompts (sin generar nada)
    python generate_character_ad.py --brief sensei.json --dry-run

    # Video con duración personalizada
    python generate_character_ad.py --brief sensei.json --with-video --video-duration 15

Dependencias:
    pip install google-genai pandas httpx

Variables de entorno:
    GEMINI_API_KEY      — API key de Gemini (NanoBanana Pro)
    HIGGSFIELD_TOKEN    — Token de sesión de Higgsfield (para video vía MCP)
"""

import argparse
import base64
import csv
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

# ── Config ──────────────────────────────────────────────
SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = Path.cwd() / "character-output"
GEMINI_MODEL = "gemini-2.5-flash-preview"
HIGGSFIELD_MCP_URL = "https://mcp.higgsfield.ai/mcp"

# Modelos de video disponibles en Higgsfield
VIDEO_MODELS = {
    "veo": {"max_duration": 8, "quality": "cinematic", "best_for": "realismo, text-to-video"},
    "kling": {"max_duration": 10, "quality": "high", "best_for": "consistencia de personaje"},
    "seedance": {"max_duration": 15, "quality": "cinematic", "best_for": "movimiento fluido, baile"},
    "minimax": {"max_duration": 6, "quality": "good", "best_for": "rápido, barato"},
}


# ═══════════════════════════════════════════════════════════
# CARGA Y VALIDACIÓN
# ═══════════════════════════════════════════════════════════

def load_brief(path: str) -> dict:
    """Cargar y validar character brief JSON."""
    with open(path) as f:
        brief = json.load(f)

    required = ["identity", "appearance", "environment", "prompts"]
    for field in required:
        if field not in brief:
            raise ValueError(f"Brief inválido: falta campo '{field}'")
    return brief


# ═══════════════════════════════════════════════════════════
# PROMPTS — IMAGEN (NanoBanana Pro)
# ═══════════════════════════════════════════════════════════

def build_image_prompts(brief: dict) -> dict[str, str]:
    """Construir 3 prompts de imagen NanoBanana a partir del brief."""
    anchor = brief["prompts"]["anchor"]
    lighting = brief["prompts"]["lighting"]
    camera = brief["prompts"]["camera_language"]

    return {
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


# ═══════════════════════════════════════════════════════════
# PROMPTS — VIDEO (Higgsfield MCP)
# ═══════════════════════════════════════════════════════════

def build_video_prompt(brief: dict, duration_sec: int) -> str:
    """Construir prompt de video con la misma identidad del personaje.

    Higgsfield usa Soul para mantener consistencia. El prompt describe
    al MISMO personaje con los mismos rasgos del anchor + una acción suave.
    """
    anchor = brief["prompts"]["anchor"]
    env = brief["environment"]["primary_location"]
    lighting = brief["prompts"]["lighting"]
    name = brief["identity"]["name"]

    # Acción simple y natural — el personaje NO debe hacer cosas complejas
    # porque los modelos de video actuales fallan con movimientos muy específicos.
    actions = {
        6: "slowly turns head toward camera with a calm expression, slight nod",
        8: "gentle hand gesture while speaking, warm smile, natural pause",
        10: "walks slowly through the space, stops, looks at viewer with knowing expression",
        15: "enters frame calmly, demonstrates a simple movement with hands, bows slightly",
    }
    action = actions.get(duration_sec, actions[8])

    return (
        f"Video of {anchor}, in {env}, {lighting}. "
        f"{action}. "
        f"Documentary style, natural camera movement, no cuts, "
        f"photorealistic, consistent character, cinematic but natural. "
        f"Duration: {duration_sec} seconds."
    )


def select_video_model(duration_sec: int) -> str:
    """Seleccionar el mejor modelo según duración deseada."""
    if duration_sec <= 6:
        return "minimax"
    elif duration_sec <= 8:
        return "veo"
    elif duration_sec <= 10:
        return "kling"
    else:
        return "seedance"


# ═══════════════════════════════════════════════════════════
# GENERACIÓN — Imágenes (Gemini NanoBanana)
# ═══════════════════════════════════════════════════════════

def generate_image(prompt: str, api_key: str) -> Optional[bytes]:
    """Generar imagen con Gemini NanoBanana Pro. Retorna bytes."""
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


# ═══════════════════════════════════════════════════════════
# GENERACIÓN — Video (Higgsfield MCP)
# ═══════════════════════════════════════════════════════════

def _call_higgsfield_mcp(tool_name: str, arguments: dict, token: str, timeout: int = 120) -> dict:
    """Llamar a una tool del MCP de Higgsfield vía HTTP JSON-RPC.

    El MCP de Higgsfield usa SSE para streaming pero también acepta JSON-RPC
    directo en el endpoint /mcp para tools individuales.
    """
    try:
        import httpx
    except ImportError:
        print("⚠️  httpx no instalado. Instalá con: pip install httpx")
        return {"error": "httpx not installed"}

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments,
        },
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
    }

    try:
        with httpx.Client(timeout=timeout) as client:
            resp = client.post(HIGGSFIELD_MCP_URL, json=payload, headers=headers)
            resp.raise_for_status()
            return resp.json()
    except httpx.HTTPStatusError as e:
        return {"error": f"HTTP {e.response.status_code}: {e.response.text[:200]}"}
    except Exception as e:
        return {"error": str(e)}


def generate_video_higgsfield(
    brief: dict,
    token: str,
    duration_sec: int = 8,
    output_dir: Optional[Path] = None,
) -> Optional[dict]:
    """Generar video con Higgsfield MCP usando el mismo personaje.

    Flujo:
    1. Construir prompt de video desde el brief del personaje
    2. Seleccionar modelo según duración
    3. Llamar al MCP de Higgsfield (generate_video tool)
    4. Esperar a que termine la generación asíncrona
    5. Descargar el video resultante

    Retorna dict con:
        video_path, video_url, model_used, duration, prompt
    """
    prompt = build_video_prompt(brief, duration_sec)
    model = select_video_model(duration_sec)

    print(f"   🎬 Modelo: {model} | Duración: {duration_sec}s")
    print(f"   📝 Prompt: {prompt[:150]}...")

    # Intentar generar vía MCP
    result = _call_higgsfield_mcp(
        "generate_video",
        {
            "prompt": prompt,
            "model": model,
            "duration": duration_sec,
            "aspect_ratio": "9:16",       # Vertical — Reels/TikTok
            "style": "documentary",
            "character_consistency": True,  # Soul training
            "character_anchor": brief["prompts"]["anchor"],
        },
        token=token,
        timeout=180,  # 3 min para generación
    )

    if "error" in result:
        print(f"   ❌ Error MCP: {result['error']}")
        return None

    # El MCP retorna un job_id para generación asíncrona
    job_id = result.get("result", {}).get("job_id") or result.get("result", {}).get("id")
    if not job_id:
        # Podría retornar video directo
        video_url = result.get("result", {}).get("video_url") or result.get("result", {}).get("url")
        if video_url:
            return _download_video(video_url, brief, output_dir, model, duration_sec, prompt)
        print(f"   ❌ No se encontró job_id ni video_url en respuesta")
        return None

    # ── Polling hasta que termine ──
    print(f"   ⏳ Job: {job_id} — esperando generación...")
    max_attempts = 30
    for attempt in range(max_attempts):
        time.sleep(10)
        status_result = _call_higgsfield_mcp(
            "get_job_status",
            {"job_id": job_id},
            token=token,
            timeout=30,
        )
        if "error" in status_result:
            continue

        status = status_result.get("result", {}).get("status", "processing")
        if status == "completed":
            video_url = status_result.get("result", {}).get("video_url")
            if video_url:
                return _download_video(video_url, brief, output_dir, model, duration_sec, prompt)
            break
        elif status == "failed":
            error_msg = status_result.get("result", {}).get("error", "desconocido")
            print(f"   ❌ Generación falló: {error_msg}")
            return None
        else:
            dots = "." * ((attempt % 3) + 1)
            print(f"   {status}{dots}", end="\r")

    print(f"   ⚠️  Timeout esperando video ({(max_attempts * 10)}s)")
    return None


def _download_video(
    url: str,
    brief: dict,
    output_dir: Optional[Path],
    model: str,
    duration_sec: int,
    prompt: str,
) -> Optional[dict]:
    """Descargar video desde URL y guardar localmente."""
    try:
        import httpx
    except ImportError:
        return {"video_url": url, "model_used": model, "duration": duration_sec, "prompt": prompt}

    brief_id = brief.get("character_id", brief["identity"]["name"].lower().replace(" ", "-"))
    ext = ".mp4"
    video_filename = f"{brief_id}-video-{duration_sec}s{ext}"
    video_path = (output_dir or Path.cwd()) / video_filename

    try:
        with httpx.Client(timeout=300) as client:
            resp = client.get(url)
            resp.raise_for_status()
            with open(video_path, "wb") as f:
                f.write(resp.content)
        size_mb = len(resp.content) / (1024 * 1024)
        print(f"   ✅ Video descargado: {video_path} ({size_mb:.1f} MB)")
        return {
            "video_path": str(video_path),
            "video_url": url,
            "model_used": model,
            "duration": duration_sec,
            "prompt": prompt,
        }
    except Exception as e:
        print(f"   ⚠️  No se pudo descargar video: {e}")
        return {"video_url": url, "model_used": model, "duration": duration_sec, "prompt": prompt}


# ═══════════════════════════════════════════════════════════
# COPIES MOHATNSR
# ═══════════════════════════════════════════════════════════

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


# ═══════════════════════════════════════════════════════════
# EXPORTACIÓN CSV
# ═══════════════════════════════════════════════════════════

def export_csv(
    rows: list[dict],
    output_dir: Path,
    brief_id: str,
    has_video: bool = False,
) -> Path:
    """Exportar CSV listo para Meta Ads."""
    csv_path = output_dir / f"{brief_id}-meta-ads.csv"
    fieldnames = [
        "ad_name", "creative_type", "media_path", "primary_text",
        "headline", "cta", "audience", "funnel_stage"
    ]
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path


# ═══════════════════════════════════════════════════════════
# MANIFIESTO
# ═══════════════════════════════════════════════════════════

def build_manifest(
    brief: dict,
    variations: list[str],
    image_paths: dict,
    copies: dict,
    video_result: Optional[dict],
    output_dir: Path,
) -> dict:
    """Construir manifiesto de salida con todo el lote."""
    manifest = {
        "generated_at": datetime.now().isoformat(),
        "pipeline_version": "2.0.0",
        "character": brief["identity"],
        "variations": {},
        "video": video_result,
    }
    for var in variations:
        manifest["variations"][var] = {
            "prompt": build_image_prompts(brief)[var],
            "image": str(image_paths.get(var, "")),
            "copy": copies.get(var, {}),
            "ad_name": f"{brief['identity']['name'].lower().replace(' ', '-')}-{var}",
        }
    return manifest


# ═══════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="🎭 Colmena AI Character Factory v2.0 — Batch Ad Generator"
    )
    parser.add_argument("--brief", required=True, help="Ruta al character brief JSON")
    parser.add_argument("--output", default=None, help="Directorio de salida")
    parser.add_argument("--dry-run", action="store_true", help="Solo generar prompts e info, sin assets")
    parser.add_argument("--api-key", default=None, help="Gemini API key (o usar GEMINI_API_KEY env)")
    parser.add_argument(
        "--with-video", action="store_true",
        help="Generar video del personaje vía Higgsfield MCP (requiere HIGGSFIELD_TOKEN)"
    )
    parser.add_argument(
        "--video-duration", type=int, default=8,
        choices=[6, 8, 10, 15],
        help="Duración del video en segundos (6/8/10/15, default: 8)"
    )
    parser.add_argument(
        "--higgsfield-token", default=None,
        help="Token de sesión de Higgsfield (o usar HIGGSFIELD_TOKEN env)"
    )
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

    # ── Generar prompts de imagen ──
    prompts = build_image_prompts(brief)
    variations = ["closeup", "medium", "context"]
    print("\n🧬 PROMPTS NANOBANANA:")
    for var in variations:
        print(f"   {var}: {prompts[var][:120]}...")

    # ── Generar prompt de video si aplica ──
    video_result = None
    video_prompt = ""
    video_model = ""
    if args.with_video:
        video_prompt = build_video_prompt(brief, args.video_duration)
        video_model = select_video_model(args.video_duration)
        print(f"\n🎬 PROMPT VIDEO ({video_model}, {args.video_duration}s):")
        print(f"   {video_prompt[:150]}...")

    # ── Dry run ──
    if args.dry_run:
        print("\n✅ Dry run completado.")
        data = {"prompts": prompts}
        if args.with_video:
            data["video_prompt"] = video_prompt
            data["video_model"] = video_model
        prompts_path = output_dir / f"{brief_id}-prompts.json"
        with open(prompts_path, "w") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"   Prompts guardados en: {prompts_path}")
        return

    # ── Generar imágenes ──
    api_key = args.api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("⚠️  No se encontró GEMINI_API_KEY. Abortando.")
        print("   Exportá GEMINI_API_KEY o pasá --api-key para generar imágenes.")
        return

    image_paths = {}
    print("\n🖼️  IMÁGENES (NanoBanana Pro):")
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

    # ── Generar video ──
    if args.with_video:
        hf_token = args.higgsfield_token or os.environ.get("HIGGSFIELD_TOKEN")
        if not hf_token:
            print("\n⚠️  --with-video requiere HIGGSFIELD_TOKEN. Video omitido.")
            print("   Obtené tu token de https://higgsfield.ai/dashboard y exportalo:")
            print("   export HIGGSFIELD_TOKEN=tu_token")
        else:
            print(f"\n🎬 VIDEO (Higgsfield MCP — {args.video_duration}s):")
            video_result = generate_video_higgsfield(
                brief, hf_token, args.video_duration, output_dir
            )
            if video_result:
                vp = video_result.get("video_path", video_result.get("video_url", "?"))
                print(f"   ✅ Video: {vp}")
            else:
                print("   ⚠️  No se pudo generar video. Continuando con imágenes solamente.")

    # ── Generar copies ──
    copies = {}
    print("\n📝 COPIES MOHATNSR (TOF):")
    for var in variations:
        copy = generate_copy(brief, var)
        copies[var] = copy
        print(f"   {var}: \"{copy['headline']}\"")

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
            "media_path": image_paths.get(var, ""),
            "primary_text": copies[var]["primary_text"],
            "headline": copies[var]["headline"],
            "cta": "",
            "audience": audience_str,
            "funnel_stage": "TOF",
        })

    # Agregar fila de video si se generó
    if video_result and video_result.get("video_path"):
        csv_rows.append({
            "ad_name": f"{brief_id}-video-{args.video_duration}s",
            "creative_type": "VIDEO",
            "media_path": video_result.get("video_path", video_result.get("video_url", "")),
            "primary_text": copies["medium"]["primary_text"],
            "headline": copies["medium"]["headline"],
            "cta": "",
            "audience": audience_str,
            "funnel_stage": "TOF",
        })

    csv_path = export_csv(csv_rows, output_dir, brief_id, has_video=bool(video_result))
    print(f"\n📊 CSV Meta Ads: {csv_path}")

    # ── Guardar manifiesto ──
    manifest = build_manifest(brief, variations, image_paths, copies, video_result, output_dir)
    manifest_path = output_dir / f"{brief_id}-manifest.json"
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"📋 Manifiesto: {manifest_path}")

    # ── Resumen ──
    img_count = sum(1 for p in image_paths.values() if p)
    has_vid = " + 1 video" if video_result and video_result.get("video_path") else ""
    print(f"\n✅ LOTE COMPLETO: {img_count}/3 imágenes{has_vid}, {len(copies)} copies, 1 CSV")
    print(f"   Personaje: {name}")
    print(f"   Funnel: TOF → Mohatnsr")
    print(f"   Listo para subir a Meta Ads.")

    # ── Instrucciones si no se generó video ──
    if args.with_video and not video_result:
        print(f"\n💡 Para generar video la próxima vez:")
        print(f"   1. Logueate en https://higgsfield.ai")
        print(f"   2. Obtené tu token de sesión del dashboard")
        print(f"   3. export HIGGSFIELD_TOKEN=tu_token")
        print(f"   4. Volvé a correr con --with-video")


if __name__ == "__main__":
    main()
