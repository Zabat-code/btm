# 11 · Sistema de afinidad balanceado (con bloqueo al completar el arco)

[Índice](../00_indice.md) · Revisión: 31 octubre 2026

**Estado:** PROPUESTA / BORRADOR. No es canon. Describe un cambio de sistema; no modifica el código del juego. El boceto de código es orientativo.

**Problema que resuelve:** hoy la afinidad sube de forma **desbalanceada** (Mira concentra el foco y las oportunidades; Wren recibe +10 al reclutarse frente a +5 del resto) y no hay una regla clara de qué la sube. Además, al completar el arco de un personaje, una ruptura de romance puede "borrar" la afinidad, lo que contradice la idea de que ese vínculo ya es profundo.

---

## 1. Diagnóstico del sistema actual (`game/06_afinidad.rpy`)

| Aspecto | Estado actual | Problema |
|---|---|---|
| Rango | 0–100, clamp en `modificar_afinidad` | OK |
| Umbrales | bloqueada <25, básica <50, mejorada <75, fuerte ≥75 | OK |
| Romance | exige ≥80 **y** estar en `party_activa` | OK |
| Subida | deltas dispersos por el código, sin regla unificada | **Favoritismo** (Mira tiene más escenas) |
| Bonos de reclutamiento | Mira/Dorian/Theron/Elyra/Sable +5; **Wren +10** | Inconsistente |
| Ruptura | `romper_romance` baja a 75 | Borra el vínculo aunque el arco esté completo |

**Causa raíz del favoritismo:** no es el *código* de afinidad, sino que **las oportunidades de subirla no están igualadas por personaje**. La solución es doble: (a) igualar oportunidades y bonos, y (b) poner **rendimiento decreciente** para que no se pueda "farmear" a un solo personaje.

---

## 2. Principios del sistema nuevo

1. **Igualdad de oportunidad, no igualdad de números.** Cada personaje tiene el mismo *acceso* a subir afinidad (mismas categorías de fuente), aunque las escenas sean distintas.
2. **Rendimiento decreciente.** Cuanta más afinidad tienes, menos sube cada interacción. Esto empuja al jugador a repartir la atención, sin castigarlo.
3. **Sin penalizaciones ocultas.** La afinidad solo baja por una **traición o ruptura explícita y telegrafiada**, nunca por "no hablarle un día".
4. **Bloqueo al completar el arco.** Cuando `arc_stage[pid] >= 4` (arco completo), la afinidad de ese personaje **no puede bajar**: el vínculo profundo es permanente.
5. **Transparencia.** El jugador siempre ve *por qué* cambió la afinidad.

---

## 3. Fuentes de afinidad unificadas (balanceadas)

Todas las subidas se clasifican en **cinco categorías**, y cada personaje tiene acceso igual a cada una:

| Categoría | Cuándo | Valor base | Notas de balance |
|---|---|---|---|
| **Reclutamiento** | Al unirse | **+5 (todos)** | Normalizar Wren de +10 a +5 |
| **Arco personal** | Al completar etapas | +10 (etapa 2), +15 (etapa 3), **+25 (etapa 4, bloquea)** | Total idéntico por personaje: +50 |
| **Hangout / cita** | Interacción de día a día (archivo 10) | +3 (repetible) | Sujeto a rendimiento decreciente |
| **Convivencia** | Escena de `69_convivencia_companeros.rpy` | +2 | Una vez por escena |
| **Elección de historia** | Responder según los valores del personaje | +5 | Una vez por elección; sin respuesta "correcta" universal |

**Regla clave:** el total alcanzable **por fuentes fijas** (reclutamiento + arco) es el mismo para todos: `+5 +50 = +55`. El resto (hangouts, convivencia, elecciones) es lo que diferencia a los personajes **según el jugador**, no según el guion.

---

## 4. Rendimiento decreciente (anti-favoritismo)

En `modificar_afinidad`, las subidas se escalan según el nivel actual:

| Afinidad actual | Multiplicador de subida |
|---|---|
| < 50 | ×1 (subida completa) |
| 50–74 | ×½ |
| ≥ 75 | ×¼ (mínimo +1) |

**Efecto:** subir un personaje de 80 a 100 cuesta cuatro veces más que subirlo de 20 a 40. El jugador que quiera "maximizar" a uno solo se encontrará con que es **mucho más eficiente repartir**, lo que produce balance de forma natural, sin prohibir nada.

---

## 5. Bloqueo al completar el arco

**Regla:** cuando un personaje completa su arco (`arc_stage[pid] = 4`), se marca `afinidad_bloqueada[pid] = True`. Desde ese momento:

- **La afinidad no puede bajar** por ninguna vía (ni ruptura de romance ni elección negativa).
- Puede seguir subiendo hasta 100 con normalidad.

**Justificación narrativa:** completar el arco de un personaje significa que Kael y ese personaje han construido un vínculo **que ya no depende de un malentendido ni de un tropiezo**. Romper un romance puede doler, pero **la amistad profunda sobrevive**. Es el equivalente mecánico a "hemos pasado demasiado juntos como para que esto nos separe".

**Interacción con el romance:** `romper_romance` sigue poniendo `romance_state = "roto"` y `heartbroken = True`, pero **ya no baja la afinidad si está bloqueada**.

---

## 6. Boceto de código (orientativo, no implementado)

```python
# ════════════════════════════════════════════════════════════════
# PROPUESTA — afinidad balanceada + bloqueo por arco
# Borrador para revisión; NO sustituye 06_afinidad.rpy todavía.
# ════════════════════════════════════════════════════════════════

default afinidad_bloqueada = {}   # pid -> True si el arco está completo

def modificar_afinidad(pid, delta):
    # 1) Bloqueo: con arco completo, la afinidad no baja.
    if delta < 0 and afinidad_bloqueada.get(pid, False):
        return afinidad.get(pid, 0)

    actual = afinidad.get(pid, 0)

    # 2) Rendimiento decreciente en las subidas.
    if delta > 0:
        if actual >= 75:
            delta = max(1, delta // 4)
        elif actual >= 50:
            delta = max(1, delta // 2)

    afinidad[pid] = max(0, min(100, actual + delta))
    return afinidad[pid]

def bloquear_afinidad_arco(pid):
    """Llamar justo después de arc_stage[pid] = 4."""
    afinidad_bloqueada[pid] = True

def romper_romance(pid):
    romance_state[pid] = "roto"
    heartbroken[pid] = True
    # La ruptura romántica no borra un vínculo de arco completo.
    if not afinidad_bloqueada.get(pid, False) and afinidad.get(pid, 0) > 75:
        afinidad[pid] = 75
```

**Dónde enganchar el bloqueo:** al final de cada arco, donde hoy se escribe `$ arc_stage["<pid>"] = 4`, añadir:

```renpy
$ bloquear_afinidad_arco("<pid>")
```

Archivos afectados: `50_arcos_mira.rpy`, `51_arcos_dorian.rpy`, `52_arcos_wren.rpy`, `53_arcos_theron.rpy`, `54_arcos_elyra.rpy`, `55_arcos_sable.rpy` (y `56_arcos_bram.rpy` si se desea incluir a Bram).

---

## 7. Transparencia (que se sienta justo)

**Propuesta:** cuando la afinidad cambie, el aviso (`renpy.notify`) indique **por qué**:

> `Afinidad con Mira +3 · la ayudaste a ordenar las hierbas`
> `Afinidad con Sable +2 · entrenaste con ella`

Esto evita la sensación de "números que suben por arte de magia" y hace que el jugador entienda **exactamente qué acción produjo qué resultado**. Es la base de la sensación de justicia.

**Regla adicional:** ninguna elección "neutra" (como una despedida normal o no regalar nada) debe bajar afinidad. Las bajadas solo ocurren en **eventos de traición/ruptura** claramente señalados.

---

## 8. Resumen

| Objetivo del usuario | Solución propuesta |
|---|---|
| Sistema para subir afinidad | 5 categorías unificadas de fuente, con valores fijos por arco |
| Balanceado / sin favoritismo | Oportunidades igualadas + rendimiento decreciente + normalizar bonos (Wren +5) |
| Se sienta justo | Transparencia (aviso con causa) + sin penalizaciones ocultas |
| No baje al completar arco | `afinidad_bloqueada` + `romper_romance` respeta el bloqueo |

## 9. Decisiones de Gerardo pendientes

1. Confirmar los multiplicadores de rendimiento decreciente (×1 / ×½ / ×¼).
2. Aprobar el total fijo por arco (+50) y el reclutamiento uniforme (+5).
3. Confirmar que Bram también se bloquea al completar su arco.
4. Aprobar que la ruptura de romance **no** baje afinidad cuando el arco está completo.
5. Aprobar el aviso con causa ("Afinidad con X +N · motivo").
6. Decidir si los hangouts repetibles tienen un tope diario (una vez por tanda por personaje).
