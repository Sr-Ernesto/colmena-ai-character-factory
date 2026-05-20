# 🎬 AI Video Generation Landscape 2026 — Para Personajes UGC/Native Ads

> Investigación masiva (Mayo 2026). Fuentes: Higgsfield pricing page, Flowith.io, Segmind, Cometly, VO3AI, Hyperstack, PPC Land, 44+ búsquedas SearXNG.

---

## MODELOS DISPONIBLES EN HIGGSFIELD (con créditos)

| Modelo | Créditos | Duración | Mejor para |
|--------|:--------:|:--------:|-----------|
| **Seedance 2.0 720p** | 22cr/5s | 5s | UGC orgánico, TikTok-style |
| Seedance 2.0 Fast 720p | 17cr/5s | 5s | Iteración rápida |
| **Kling 3.0 720p** | 7cr/5s | 5s | Versatile, bajo costo |
| Kling 3.0 1080p | 8cr/5s | 5s | Mayor calidad |
| **Google Veo 3.1 720p** | 29cr/4s | 4s | Cinematográfico, premium |
| Google Veo 3.1 Fast 720p | 11cr/4s | 4s | Veo barato |
| Google Veo 3 720p | 58cr/8s | 8s | Máxima calidad |
| Sora 2 720p | 10cr/4s | 4s | Versatile |
| Wan 2.6 720p | 13cr/5s | 5s | Open-source feel |
| Hailuo 2.3 768p | 6cr/6s | 6s | Bajo costo |
| Seedance 1.5 720p | 3cr/5s | 5s | Ultra-barato |

---

## HIGGSFIELD PRICING REAL (Mayo 2026)

| Plan | Precio | Créditos/mes | Videos aprox |
|------|:------:|:------------:|:------------:|
| **Free** | $0 | ~50cr | ~5 videos (watermark, NO comercial) |
| **Starter** | $15/mo | 200cr | ~23 Kling / ~18 Seedance |
| **Plus** | $39/mo | 1,000cr | ∞ Kling + ~45 Seedance + ~90 Veo Fast |
| **Ultra** | $99/mo | Ilimitado* | Nano Banana ∞ + Kling ∞ |
| **Business** | $62/seat/mo | Custom | API + team |

**Truco de escala:** Kling 3.0 es UNLIMITED en plan Plus. Usar Kling para volumen, Seedance/Veo para calidad.

### Clasificación de uso por modelo para La Colmena

| Etapa Funnel | Modelo recomendado | Por qué |
|:---:|---|---|
| **TOF** (native ads) | **Seedance 2.0** | Se siente como video de celular, no como ad |
| **MOF** (educación) | **Kling 3.0** | Unlimited, buen balance calidad/costo |
| **BOF** (conversión) | **Veo 3.1 Fast** | Cinematográfico pero barato (11cr/4s) |

---

## GOOGLE VEO 3.1 — GRATIS VIA GOOGLE VIDS

**Acceso:** `vids.new` con cualquier cuenta Google

| Feature | Cuenta Free | **Gemini Pro ($19.99)** | Ultra ($249.99) |
|---------|:-----------:|:----------------------:|:---------------:|
| Videos/mes | 10 | 10 | 1,000 |
| AI Avatars | ❌ | ✅ | ✅ |
| Control total avatar | ❌ | ✅ | ✅ |
| Música AI (Lyria 3) | ❌ | ✅ | ✅ |
| Sin watermark | ✅ | ✅ | ✅ |
| Uso comercial | ✅ | ✅ | ✅ |

**Truco:** Múltiples cuentas Google = múltiples quotas. 5 cuentas Pro = 50 videos/mes + AI Avatars.

---

## HIGGSFIELD MCP & CLI — INTEGRACIÓN CON HERMES

**Repo:** `github.com/higgsfield-ai/cli`

```bash
npm install -g @higgsfield/cli
higgsfield auth login
npx skills add higgsfield-ai/skills
```

**Soporta:** Claude, OpenClaw, **Hermes Agent**, NemoClaw (MCP protocol)

**30+ modelos:** Soul, Cinema Studio, Flux, Seedream, Kling, Hailuo, Veo, Seedance, WAN, Sora 2

**Features relevantes:**
- Marketing Studio — URL/foto → campaña completa
- Ad Engine — brief → video UGC ("replaces $5K/mo agency")
- Brand Builder — de cero a brand rentable
- Virality Predictor — engagement score antes de publicar
- Sin API key — solo MCP server URL + auth por browser

---

## ALTERNATIVAS OPEN SOURCE (Local)

| Modelo | GitHub | VRAM mín | Duración | Nota |
|--------|--------|:--------:|:--------:|------|
| **Wan 2.1** | `Wan-Video/Wan2.1` | 8GB | 12s | 14B params, multilingüe |
| **SkyReels V1** | `SkyworkAI/SkyReels-V1` | 80GB | 12s | Human-centric, 33 expresiones |
| **LTXVideo** | `Lightricks/LTXVideo` | 12GB | ~5s | Ultra-rápido, ComfyUI |
| **HunyuanVideo** | `Tencent/HunyuanVideo-I2V` | 80GB | 15s | 13B params, beats Runway Gen-3 |
| **CogVideoX-5B** | `THUDM/CogVideoX-5B` | ~16GB | 6s | Entry-level |
| **Open-Sora 2.0** | `hpcaitech/Open-Sora` | ~24GB | ~10s | Ecosystem fuerte |

---

## STACK GANADOR PARA LA COLMENA

```
Nivel 1 (Gratis):   Google Vids × 5 cuentas = 50 videos/mes
Nivel 2 ($39/mo):   Higgsfield Plus = ∞ Kling + 45 Seedance + 90 Veo Fast
Nivel 3 (Local):    Wan 2.1 en RTX 3070 = ilimitado (requiere GPU)
Nivel 4 (MCP):      Higgsfield CLI → Hermes = pipeline automatizado
```

---

## REFERENCIAS FUENTES

- Higgsfield pricing page (scrapeado con browser, Mayo 2026)
- Flowith.io — "Higgsfield Pricing Explained: Free vs Creator vs Studio"
- Segmind — "Is Higgsfield Free? Plans, Limits, and Video Caps"
- VO3AI — "Higgsfield Pricing Exposed"
- PPC Land — "Google Vids gets free Veo 3.1" (Abril 2026)
- Cometly — "9 Best Free AI UGC Video Generators"
- Hyperstack — "Top 7 Open-Source Video Generation Models"
- @NahFlo2n (X) — "$22k/day health brands using weird authority angles"
- @mohatnsr (X) — "Comment faire des native ads qui convertissent"
