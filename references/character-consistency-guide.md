# 🧬 Character Consistency Guide — Sin LoRA, Full NanoBanana Pro

> Guía avanzada para mantener el MISMO personaje a través de múltiples generaciones sin usar LoRA ni Stable Diffusion. 
> Técnica validada con Gemini NanoBanana Pro. Mayo 2026.

---

## ⚠️ EL PROBLEMA

NanoBanana Pro (Gemini) no tiene LoRA. Cada generación es independiente. Si pedís "un señor japonés de 67 años", cada imagen será un señor japonés DISTINTO. Para campañas de anuncios necesitamos que los 3 ángulos (close-up, medio, contexto) sean CLARAMENTE la misma persona.

---

## 🎯 LA SOLUCIÓN: El Sistema de Repetición Exacta

### Paso 1 — Definir el "Anchor" (Rasgos Invariables)

Cada personaje tiene un bloque de texto que NUNCA cambia entre generaciones. Este bloque define su identidad visual única:

```
✅ BUEN ANCHOR (Sensei Japonés):
"67-year-old japanese sensei with a long white beard and weathered skin, deep wrinkles around eyes, wearing a slightly faded indigo kimono with frayed edges"

❌ MAL ANCHOR (genérico):
"older japanese man in traditional clothes"
```

**El anchor debe incluir SIEMPRE:**
- Edad exacta
- Etnia/nacionalidad
- Rasgos faciales distintivos (barba, arrugas, cicatrices, manchas)
- Textura de piel (curtida, suave, con poros, manchas de sol)
- Ropa específica (color, material, estado)

**Regla de oro:** Copiá y pegá el anchor LITERALMENTE. Ni una coma diferente. Si NanoBanana ve "white beard" en un prompt y "silver beard" en otro, genera personas distintas.

### Paso 2 — Mantener el "Camera Language"

El mismo estilo fotográfico en TODAS las variaciones:

```
✅ CONSISTENTE:
"shot at eye level with 50mm lens feel, shallow depth of field, documentary portrait, natural tones"

❌ INCONSISTENTE (mezclar estilos):
Foto 1: "50mm portrait"
Foto 2: "wide angle action shot"  
Foto 3: "macro detail"
```

**Camera Language fijo por personaje:**

| Tipo de personaje | Lente | Ángulo | DOF | Estilo |
|------------------|-------|--------|-----|--------|
| Autoridad cercana | 50mm | eye-level | shallow | documentary portrait |
| Entorno + acción | 35mm | eye-level | medium | documentary lifestyle |
| Intimidad | 85mm | slight overhead | very shallow | candid portrait |

### Paso 3 — Mismo Tipo de Luz

La luz define la "atmósfera" del personaje. Si cambiás de "morning golden light" a "studio softbox", NanoBanana reinterpreta TODO.

```
✅ LUZ FIJA PARA SENSEI:
"soft morning light filtering through shoji paper screens"

❌ VARIACIÓN:
Foto 1: "morning light through shoji"
Foto 2: "afternoon window light" 
Foto 3: "golden hour"
```

**Elegí UNA luz y mantenela:**

| Tipo de luz | Frase exacta a repetir |
|-------------|----------------------|
| Mañana suave | `soft morning light filtering through [window/screens]` |
| Tarde dorada | `late afternoon golden light with soft shadows` |
| Ventana lateral | `natural side light from a large window, half face illuminated` |
| Interior cálido | `warm indoor evening light from a single lamp, cozy shadows` |
| Día nublado | `diffused overcast afternoon light, soft shadows` |
| Altura andina | `high-altitude afternoon light with crisp shadows` |

---

## 📐 PROTOCOLO DE 3 VARIACIONES

Cada personaje se genera en 3 variaciones con prompts que comparten anchor + camera language + luz, pero cambian SOLO la pose/acción/entorno:

### Variación 1: Close-Up (Retrato)
```
[ANCHOR COMPLETO], [LUZ], seated in [ENTORNO BASE], 
shot at eye level with 50mm lens feel, shallow depth of field, 
documentary portrait, photorealistic candid photo, natural tones
```

### Variación 2: Medio (Acción)
```
[ANCHOR COMPLETO], [LUZ], [ACCIÓN/POSE] in [ENTORNO BASE], 
shot at medium with 50mm lens feel, shallow depth of field, 
documentary lifestyle photo, natural tones
```

### Variación 3: Contexto (Entorno + Actividad)
```
[ANCHOR COMPLETO], [LUZ], [ACCIÓN COMPLEJA] in [ENTORNO COMPLETO],
[OBJETOS DE CONTEXTO], shot at medium-full with 35mm lens feel,
environmental documentary photo, natural tones
```

**⚠️ LO ÚNICO QUE CAMBIA:** la acción/pose y los objetos de contexto. El anchor, la luz, y el camera language son IDÉNTICOS.

---

## 🔍 CHECKLIST DE VALIDACIÓN

Antes de producir en batch, validá las 3 imágenes generadas:

| Check | Qué mirar |
|-------|-----------|
| **Rostro** | ¿Misma estructura ósea? ¿Mismas arrugas en mismos lugares? |
| **Piel** | ¿Mismo tono? ¿Mismas manchas/marcas? |
| **Pelo** | ¿Mismo color, textura, estilo? |
| **Ropa** | ¿Misma prenda? ¿Mismo color? ¿Mismo estado (gastado/nuevo)? |
| **Iluminación** | ¿Mismo mood lumínico? ¿Dirección de luz consistente? |
| **Edad** | ¿Parece la misma edad en las 3 fotos? |

**Criterio de aprobación:** Un extraño debe poder identificar que son 3 fotos de la MISMA persona en el MISMO día. Si alguna falla, regenerarla con el MISMO prompt exacto.

---

## 🧪 TÉCNICA AVANZADA: "Variaciones Dentro del Anchor"

Para personajes que necesitan cambiar de ropa o entorno entre anuncios PERO seguir siendo reconocibles, usá un **anchor parcial**:

```
ANCHOR PARCIAL (lo que NUNCA cambia):
"67-year-old japanese sensei with a long white beard, weathered skin, 
deep wrinkles around eyes, bald head with age spots"

ANCHOR COMPLETO (agrega ropa + entorno):
"...wearing a slightly faded indigo kimono with frayed edges, 
seated on a polished wooden dojo floor near shoji screens"
```

El anchor parcial garantiza la identidad. El resto puede variar para diferentes contextos de anuncio.

---

## ❌ ERRORES COMUNES (Y CÓMO EVITARLOS)

### Error 1: "Voy a mejorar el prompt" entre generaciones

```
❌ Generación 1: "weathered skin"
   Generación 2: "sun-damaged skin with visible pores"  ← NUNCA
   
✅ Misma frase, literal, copy-paste. Siempre.
```

### Error 2: Cambiar el adjetivo de la ropa

```
❌ "slightly faded indigo kimono" → "dark blue worn kimono"
   Para NanoBanana son prendas distintas.
   
✅ Misma descripción, sinónimos PROHIBIDOS.
```

### Error 3: Usar "cinematic" o "ultra detailed"

```
❌ "cinematic lighting, ultra detailed, 8K, masterpiece"
   Esto activa el modo "render" de NanoBanana y produce piel plástica.
   
✅ "photorealistic candid photo, natural textures, imperfect"
```

### Error 4: Generar de una en vez de batch

```
❌ Generar close-up → revisar → generar medio → revisar → ...
   Entre revisión y revisión se pierde la "intención" del prompt original.
   
✅ Generar las 3 variaciones DE UNA. Mismo momento, misma "mente" del prompt.
```

---

## 📊 LÍMITES DE LA TÉCNICA

Esta técnica produce consistencia **suficiente para Meta Ads** (FB native post, nota iPhone, video clip). NO produce consistencia nivel producción cinematográfica.

**Lo que SÍ logra:**
- Mismo personaje reconocible en 3 ángulos distintos
- Consistencia de vestuario, luz y mood
- Suficiente para que el espectador NO note el cambio entre variaciones

**Lo que NO logra:**
- Expresiones faciales idénticas píxel a píxel
- Rotación 3D perfecta del personaje
- Consistencia para video del personaje hablando (para eso necesitás Higgsfield/Kling)

---

*Guía creada por René para La Colmena — Mayo 2026. Validada con 20 pruebas de consistencia en NanoBanana Pro (Gemini).*
