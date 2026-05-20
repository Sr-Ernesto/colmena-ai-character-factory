---
name: colmena-ai-character-factory
description: "Fabrica masiva de personajes AI para anuncios — 20 arquetipos de autoridad (salud/dolor, bienestar, finanzas, productividad), generacion con NanoBanana Pro, 3 modulos (factory, pipeline, crossover). Integrado con colmena-ad-image-pipeline y colmena-ad-copy-pipeline."
version: 1.0.0
category: colmena
---

# 🎭 COLMENA AI CHARACTER FACTORY — Fábrica de Personajes para Anuncios

> "$22k/day health brands are using weird authority angles like this." — @NahFlo2n, Mayo 2026

Fábrica masiva de personajes AI para anuncios que convierten. **20 arquetipos de autoridad** en 4 nichos. **Full NanoBanana Pro** — sin LoRA, sin Stable Diffusion. **3 módulos** que se integran con los pipelines de imagen y copy.

---

## 🧬 ARQUITECTURA — 3 MÓDULOS

```
MÓDULO 1: CHARACTER FACTORY
├── Arquetipos × Nicho (5 por nicho)
├── Ficha de personaje (ShortGenius adaptado)
├── Prompts NanoBanana (fórmula Miraflow)
├── Sistema de consistencia (sin LoRA)
└── Variaciones: iluminación, encuadre, pose

MÓDULO 2: CONTENT PIPELINE
├── Estrategia → Guionización → Activos → Ensamblaje → Programación → Iteración
├── Pilares de contenido por personaje
├── Ritmo semanal de producción
└── Plantillas de voiceover + subtítulos

MÓDULO 3: AD CROSSOVER
├── Personaje ↔ Producto ↔ Bloque de imagen ↔ Copy
├── Mapeo automático TOF/MOF/BOF
├── Output unificado: imagen + copy + personaje
└── CSV listo para Meta Ads
```

---

## 🎭 20 ARQUETIPOS — 4 NICHOS

### 🏥 SALUD / DOLOR (8 arquetipos)

| # | Arquetipo | Producto ideal | Edad | Rasgo clave |
|:---:|-----------|---------------|:---:|------------|
| 1 | Sensei Japonés | Dolor articular, juanetes | 67 | Kimono índigo, barba blanca, dojo |
| 2 | Abuela Curandera | Productos herbales, tés | 72 | Trenza plateada, blusa bordada, cocina |
| 3 | Médico Retirado | Anti-dolor, suplementos | 68 | Lentes de lectura, cardigan, biblioteca |
| 4 | Monje Budista | Paz mental, estrés | 64 | Túnica azafrán, patio de piedra |
| 5 | Chamán Andino | Dolor crónico, raíces | 70 | Poncho tejido, jardín medicinal |
| 6 | Enfermera Veterana | Cuidado post-operatorio | 63 | Rizos grises, estetoscopio, cocina |
| 7 | Quiropráctico Old-School | Espalda, postura | 65 | Bata blanca, consultorio vintage |
| 8 | Maestro de Yoga 70+ | Flexibilidad, movilidad | 72 | Ropa holgada, estudio con madera |

### 🌿 BIENESTAR (4 arquetipos)

| # | Arquetipo | Producto ideal | Edad | Rasgo clave |
|:---:|-----------|---------------|:---:|------------|
| 9 | Coach de Vida 60+ | Desarrollo personal | 61 | Camisa de lino, terraza al mar |
| 10 | Nutricionista Holístico | Salud digestiva | 58 | Canas, mercado de agricultores |
| 11 | Abuelita Cocinera | Nutrición familiar | 74 | Mandil con harina, cocina rústica |
| 12 | Entrenador Old-School | Fitness 50+ | 62 | Corte militar, gimnasio de ladrillos |

### 💰 FINANZAS (4 arquetipos)

| # | Arquetipo | Producto ideal | Edad | Rasgo clave |
|:---:|-----------|---------------|:---:|------------|
| 13 | Contador Retirado | Libertad financiera | 66 | Lentes de alambre, escritorio modesto |
| 14 | Abuelo Inversor | Ingresos pasivos | 71 | Barba blanca, sillón de cuero |
| 15 | Maestro de Economía | Educación financiera | 64 | Chaqueta de tweed, pizarrón |
| 16 | Banquero Arrepentido | Inversión ética | 68 | Traje arrugado, cafetería lluviosa |

### 🔨 PRODUCTIVIDAD / OFICIOS (4 arquetipos)

| # | Arquetipo | Producto ideal | Edad | Rasgo clave |
|:---:|-----------|---------------|:---:|------------|
| 17 | Carpintero Filósofo | Productividad con sentido | 59 | Mandil de lona, taller soleado |
| 18 | Artesano Mentor | Excelencia en el trabajo | 65 | Chaqueta azul, taller japonés |
| 19 | Profesor Universitario | Aprendizaje efectivo | 63 | Lentes carey, oficina de libros |
| 20 | Ingeniero Retirado | Solución de problemas | 70 | Camisa azul, mesa de dibujo |

---

## 🧬 FÓRMULA DE GENERACIÓN (NanoBanana Pro)

```
[subject], [specific real-world location], [natural lighting condition], 
[camera distance/angle], [real textures + small imperfections], 
[background context], [photorealistic candid photo], [natural color tones]
```

### Reglas de oro:
- **NO uses "cinematic" o "ultra detailed"** — mata el realismo
- **SIEMPRE agrega imperfecciones** — arrugas, piel texturizada
- **SIEMPRE ubicación específica** — "dojo con piso de madera rayada" > "habitación"
- **Luz natural > luz de estudio**

### Consistencia sin LoRA (Técnica validada Mayo 2026):

⚠️ **REGLA ABSOLUTA: Sin LoRA, sin Stable Diffusion. Full NanoBanana Pro.** Ernesto rechaza explícitamente LoRA/SD. Todo el pipeline usa exclusivamente Gemini NanoBanana Pro via API.

1. **Definir 3-4 rasgos invariables** del personaje — repetirlos LITERALMENTE en cada prompt (ej: "67-year-old japanese sensei with long white beard and weathered skin, slightly faded indigo kimono")
2. **Mismo "camera language"** en todos los prompts — misma lente, mismo ángulo, misma profundidad de campo
3. **Mismo tipo de luz** — si empezaste con "soft morning light through shoji screens", seguí con eso
4. **Cambiar SOLO pose/acción/entorno** — nunca los rasgos base
5. **Generar 3 variaciones** por personaje: close-up, medium, contexto — validar consistencia visual antes de producir en batch

**Técnica de Miraflow (probada):** El prompt describe una FOTOGRAFÍA, no un concepto. "Photorealistic candid photo" + ubicación específica + luz natural + imperfecciones. Evitar "cinematic", "ultra detailed", "studio lighting" — matan el realismo.

### Pitfall: No validarar sin criticar
Ernesto detesta que se le diga "¡excelente idea!" a todo. Si una idea tiene problemas, señalarlos ANTES de ejecutar. Dar opinión crítica primero, pedir confirmación después.

---

## 📐 FICHA DE PERSONAJE (Template)

Cada personaje se define con:

| Campo | Descripción |
|-------|-------------|
| **Nombre** | Nombre del personaje (ej: "Maestro Kenji") |
| **Nicho central** | Dolor de articulaciones |
| **Arquetipo** | Sensei japonés |
| **Edad + rasgos** | 67, barba blanca, piel curtida |
| **Audio target** | Hombres y mujeres 55-75 con dolor crónico |
| **Personalidad** | Sabio, paciente, disciplinado |
| **Tono de voz** | Pausado, profundo, con autoridad tranquila |
| **Vestuario** | Kimono índigo desgastado |
| **Entorno** | Dojo tradicional japonés |
| **Iluminación** | Luz de mañana filtrada por shoji |
| **Objetos de contexto** | Espadas de madera, tatami, bambú |
| **Gancho verbal** | "He tratado el dolor por 40 años..." |
| **Pilares de contenido** | Demostración, revelación del mecanismo, resultados |
| **Líneas rojas** | No hacer claims médicos, no prometer curas |

---

## ⚡ USO

```bash
# 1. Cargar la skill
# "Cargá colmena-ai-character-factory"

# 2. Elegir arquetipo
# "Quiero el Sensei Japonés para un producto de dolor de rodillas"

# 3. Recibir output:
#    - 3 prompts NanoBanana (close-up, medio, contexto)
#    - Copy Mohatnsr fase 1-6 con voz del sensei
#    - CSV listo para Meta Ads
```

---

## 🔗 PIPELINES INTEGRADOS

| Módulo | Pipeline Hermano | Qué recibe |
|--------|-----------------|-----------|
| Imagen | colmena-ad-image-pipeline | Bloque E (Ugly Ads), Bloque F (Avanzados) |
| Copy | colmena-ad-copy-pipeline | Método Mohatnsr fase 1-6, PAS, AIDA |
| Personaje | colmena-ai-character-factory | Arquetipo + prompts + ficha + voz |

---

## 📁 ESTRUCTURA (11 archivos — pipeline completo)

| Archivo | Descripción |
|---------|-------------|
| `SKILL.md` | Skill principal con 3 módulos, 20 arquetipos, fórmula, uso |
| `README.md` | Documentación general e instalación |
| `install.sh` | Script de instalación en ~/.hermes/skills/colmena/ |
| `references/20-archetypes-catalog.md` | Catálogo expandido — ficha completa de los 20 personajes |
| `references/nanobanana-archetype-prompts.md` | 20 prompts copy-paste + fórmula Miraflow (216 líneas) |
| `references/character-consistency-guide.md` | Sistema de consistencia sin LoRA — anchor, camera language, checklist |
| `references/content-pipeline-6-fases.md` | Pipeline ShortGenius adaptado (estrategia→guion→activos→ensamblaje→programación→iteración) |
| `references/ad-crossover-matrix.md` | Matriz personaje↔producto↔imagen↔copy |
| `references/ai-video-generation-landscape-2026.md` | Landscape de generación AI 2026 — Higgsfield, Veo, Seedance, Kling |
| `references/higgsfield-mcp-integration.md` | Integración Higgsfield MCP para video en el pipeline — endpoint, auth, planes, warnings |
| `templates/character-brief.json` | Ficha JSON individual de personaje (140 campos) |
| `templates/unified-ad-brief.json` | Brief unificado (imagen+copy+personaje) |
| `scripts/generate_character_ad.py` | **Script batch v2.0**: brief → 3 prompts → 3 imágenes (NanoBanana) → video opcional (Higgsfield MCP) → 3 copies Mohatnsr → CSV Meta Ads |

---

**Creado por René para La Colmena — Mayo 2026. v1.0.0**

*Fuentes: @NahFlo2n (X), @mohatnsr (X), ShortGenius 2026 Guide, Miraflow 50 Nano Banana Prompts, Cometly 9 AI Avatar Tools.*
