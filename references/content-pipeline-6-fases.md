# 📋 Content Pipeline — 6 Fases

> Pipeline ShortGenius 2026 adaptado para La Colmena. Producción masiva de contenido con personajes AI.

---

## VISIÓN GENERAL

```
FASE 1: ESTRATEGIA      → Definir personaje, nicho, pilares, calendario
FASE 2: GUIONIZACIÓN    → Escribir hooks, estructura Mohatnsr, copy por etapa
FASE 3: ACTIVOS         → Generar imágenes, voiceover, música, subtítulos
FASE 4: ENSAMBLAJE      → Unir imagen + copy en formatos nativos (FB post, nota iPhone, video clip)
FASE 5: PROGRAMACIÓN    → Calendario de publicación, CSV Meta Ads, scheduling
FASE 6: ITERACIÓN       → Métricas, A/B test, rotación de personajes, kill switch
```

---

## FASE 1: ESTRATEGIA (2 horas)

### 1.1 Elegir Personaje
Del catálogo de 20 arquetipos, seleccionar el que mejor encaje con el producto.

**Criterios de selección:**
- El personaje debe ser CREÍBLE para el nicho (no pongas un monje a vender suplementos de gym)
- El personaje debe tener autoridad NATURAL en el tema (experiencia, no título)
- El personaje debe conectar con el audio target por edad, género, cultura

### 1.2 Definir Pilares de Contenido

Cada personaje tiene 3 pilares. El contenido rota entre ellos semanalmente:

| Pilar | % del contenido | Objetivo |
|-------|:---:|---|
| **Demostración / Educación** | 40% | Mostrar expertise, enseñar algo útil |
| **Revelación del Mecanismo** | 35% | Explicar POR QUÉ funciona, desmontar mitos |
| **Story / Conexión Personal** | 25% | Historia del personaje, humanizar, empatía |

### 1.3 Calendario Semanal

```
LUNES    → Pilar 1: Demostración (imagen close-up + copy TOF)
MIÉRCOLES → Pilar 2: Revelación (imagen medio + copy TOF)
VIERNES  → Pilar 3: Historia personal (imagen contexto + copy TOF)
DOMINGO  → Retargeting (imagen close-up + copy MOF, solo a quienes interactuaron)
```

**Regla TOF:** Las primeras 3 semanas son TODO Top of Funnel. NADA de venta directa. Solo autoridad + identificación + mecanismo.

---

## FASE 2: GUIONIZACIÓN (3 horas por lote semanal)

### 2.1 Estructura Mohatnsr por Etapa

```
TOF — IDENTIFICACIÓN (Lunes, Miércoles)
├── Hook: "Si sentís [dolor/síntoma] al [actividad cotidiana]..."
├── Revelación: "No es tu [articulación]. Es [mecanismo real]..."
├── Historia: "Yo también pensé que era normal hasta que..."
└── CTA suave: "Guardá esto para mañana."

TOF — REVELACIÓN (Viernes)
├── Hook: "Lo que NADIE te dice sobre [tema]..."
├── Mecanismo: "Tu cuerpo hace [X] porque [Y]..."
├── Solución: "Hay [N] cosas que podés hacer HOY..."
└── CTA suave: "Comentá 'INFO' si querés saber más."

MOF — PROFUNDIZACIÓN (Domingo, solo retargeting)
├── Hook: "[Nombre], lo que te conté el lunes tiene una segunda parte..."
├── Deep dive: "Cuando empecé a hacer [X] noté [Y]..."
├── Prueba social: "Cientos de personas ya lo están haciendo..."
└── CTA medio: "Tengo un video de 5 min que lo explica. ¿Te lo mando?"
```

### 2.2 Tono de Voz por Personaje

Cada personaje tiene un archivo de tono. Usar CONSISTENTEMENTE:

| Personaje | Pronombres | Muletillas | Ritmo |
|-----------|-----------|------------|-------|
| Sensei | "usted" formal | "¿Me explico?" | Pausado |
| Abuela | "mijo/mija" | "Dios mío", refranes | Cálido |
| Médico | "usted" | "Clínicamente hablando" | Profesional |
| Monje | "tú" suave | Silencios largos | Meditativo |
| Carpintero | "vos" | "Mirá", "¿Cachái?" | Directo |

### 2.3 Checklist de Copy

- [ ] ¿El producto NO aparece en las primeras 3 frases? (regla Mohatnsr)
- [ ] ¿El copy está en PRIMERA PERSONA? (el personaje habla)
- [ ] ¿El CTA es una consecuencia lógica, no urgencia artificial?
- [ ] ¿No hay claims médicos, ni "cura", ni "milagro"?
- [ ] ¿El tono de voz es consistente con las 3 variaciones?

---

## FASE 3: ACTIVOS (4 horas por lote semanal)

### 3.1 Generación de Imágenes (NanoBanana Pro)

Para cada pieza de contenido (3 por semana), generar 3 variaciones de imagen:

```
Variación A: Close-up retrato (50mm, eye-level)
Variación B: Medio acción (50mm, mostrando movimiento/actividad)
Variación C: Contexto entorno (35mm, el personaje en su mundo)
```

**Procedimiento:**
1. Cargar `nanobanana-archetype-prompts.md`
2. Copiar el anchor del personaje seleccionado
3. Ejecutar las 3 variaciones DE UNA (batch)
4. Validar consistencia con checklist de 6 puntos
5. Si falla consistencia, regenerar la que falló con MISMO prompt

### 3.2 Voiceover (si aplica)

Si el formato lleva video con voz:
- Personajes masculinos: voz grave, pausada (ElevenLabs "Adam" o similar)
- Personajes femeninos: voz cálida, natural (ElevenLabs "Rachel" o similar)
- Ritmo: 140-160 palabras por minuto (más lento que contenido juvenil)

### 3.3 Música de Fondo

- Sin copyright (Pixabay, Uppbeat, o generada con Suno)
- Instrumental, sin voz que compita con el voiceover
- Mood consistente con el personaje (dojo = koto suave; taller = guitarra acústica)

### 3.4 Subtítulos

- Siempre en español del país target (es-CO, es-MX, es-AR)
- Fuente grande, contraste alto (blanco con borde negro)
- Mostrar 3-4 palabras a la vez (estilo Alex Hormozi)
- Palabras clave en NEGRITA

---

## FASE 4: ENSAMBLAJE (2 horas por lote semanal)

### 4.1 Formatos Nativos

Cada pieza se empaqueta en 2-3 formatos nativos:

| Formato | Dónde | Ratio | Características |
|---------|-------|:---:|---|
| **FB Native Post** | Facebook Feed | 1:1 o 4:5 | Imagen del personaje + texto nativo de FB (sin diseño de ad) |
| **Nota iPhone** | Facebook Feed | 9:16 | Captura de pantalla de nota con tipografía informal |
| **Video Clip** | Facebook/IG Reels | 9:16 | 15-30s, imagen del personaje con voiceover y subtítulos animados |

### 4.2 Unificación Imagen + Copy

1. **Imagen generada** → guardar en `/assets/personajes/[nombre]/semana-[N]/`
2. **Copy del personaje** → aplicar formato nativo (sin diseño de ad, texto plano)
3. **CSV Meta Ads** → exportar con columnas: `ad_name, image_path, primary_text, headline, cta`

### 4.3 Reglas de Ensamblaje

- **NUNCA poner logo** en TOF — mata el aspecto nativo
- **NUNCA texto sobre la imagen** en FB Native Post — que se lea como post real
- **SIEMPRE 1 persona** por imagen — consistencia visual
- **NUNCA fotos de stock** — todo generado con NanoBanana

---

## FASE 5: PROGRAMACIÓN (1 hora por lote semanal)

### 5.1 CSV Meta Ads

```csv
ad_name,creative_type,image_path,primary_text,headline,cta,audience
sensei-lun-closeup,IMAGE,/assets/sensei/s1/closeup.jpg,"He tratado el dolor de rodillas por 40 años...","Guarda esto para mañana","","Lookalike 3% dolor articular"
sensei-lun-medio,IMAGE,/assets/sensei/s1/medio.jpg,"Tu rodilla no está desgastada. Está...","","","Lookalike 3% dolor articular"
sensei-lun-contexto,IMAGE,/assets/sensei/s1/contexto.jpg,"En mi dojo en Kioto aprendí que...","","","Lookalike 3% dolor articular"
```

### 5.2 Audiencias por Fase

| Fase | Audiencia | Objetivo |
|------|-----------|----------|
| Semana 1-2 TOF | Lookalike 3%, Intereses amplios | Alcance, identificación |
| Semana 3 TOF | Intereses específicos, Custom Audience web | Engagement |
| Semana 4+ MOF | Retargeting: video views 50%+, page engagement | Profundización |

### 5.3 Frecuencia de Rotación

- **Mismo personaje:** máximo 4 semanas seguidas
- **Rotación:** cambiar de personaje al mes o si CTR baja >20%
- **Kill switch:** si después de 7 días CTR < 1% o CPM > $15, cambiar personaje

---

## FASE 6: ITERACIÓN (Semanal)

### 6.1 Métricas Clave

| Métrica | Bueno | Regular | Malo (kill) |
|---------|:---:|:---:|:---:|
| CTR (FB Feed) | > 2.5% | 1.5-2.5% | < 1% |
| CPM | < $8 | $8-15 | > $15 |
| CP Lead (si hay) | < $3 | $3-6 | > $6 |
| Engagement (likes/comments/shares) | > 3% | 1-3% | < 1% |

### 6.2 A/B Test por Personaje

Siempre testear 2 variaciones del mismo personaje:

```
Test A: Close-up con copy "identificación"
Test B: Medio con copy "revelación"
→ El que tenga mejor CTR/engagement, escalar.
```

### 6.3 Rotación de Personajes

```
Personajes activos simultáneos: 2-3 máximo
Rotación mensual:
  Mes 1: Sensei + Abuela
  Mes 2: Médico + Monje (Sensei y Abuela descansan)
  Mes 3: Chamán + Enfermera
```

### 6.4 Kill Switch

Si un personaje tiene CTR < 1% durante 7 días SEGUIDOS:
1. Pausar todos los ads de ese personaje
2. NO borrar — los datos sirven para entrenar el próximo
3. Seleccionar nuevo personaje del mismo nicho
4. Arrancar de cero con TOF (sin audiencias calientes del anterior)

---

## 📅 CALENDARIO MAESTRO

```
DÍA 1 (Lun)     → FASE 1: Estrategia (elegir personaje, pilares, calendario)
DÍA 2 (Mar)     → FASE 2: Guionización (hooks, copies Mohatnsr TOF)
DÍA 3 (Mié)     → FASE 3: Activos (generar imágenes, voiceover, música)
DÍA 4 (Jue)     → FASE 4: Ensamblaje (unir imagen+copy, formatos nativos)
DÍA 5 (Vie)     → FASE 5: Programación (CSV Meta Ads, scheduling)
DÍA 6-7 (Sab-Dom) → Publicación + FASE 6 inicial (setup tracking)
CADA LUNES       → FASE 6: Métricas semanales, A/B test, kill decisions
```

---

## 🔗 DEPENDENCIAS CON OTROS PIPELINES

| Esta fase necesita... | De este pipeline |
|------------------------|-----------------|
| FASE 3: Imágenes | `colmena-ad-image-pipeline` (bloques E, F) |
| FASE 3: NanoBanana prompts | `nanobanana-archetype-prompts.md` |
| FASE 2: Copy Mohatnsr | `colmena-ad-copy-pipeline` |
| FASE 5: CSV Meta Ads | `colmena-meta-ads` (upload automático) |
| FASE 6: Métricas | `colmena-tracking-onboarding` (GA4 + Pixel) |

---

*Pipeline adaptado de ShortGenius 2026 para La Colmena — Mayo 2026.*
