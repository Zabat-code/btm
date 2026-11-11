# Inventario de jefes y variantes — 2026-11-03

Auditoría del código y de `game/images/`. Este inventario no convierte bocetos,
placeholders ni un piloto generado en arte aprobado.

| Jefe/recurso | Sprite de combate real | Idle | Ataque | Defensa | Magia | Daño | Resultado |
|---|---|---:|---:|---:|---:|---:|---|
| Destigio / Forastero | `images/enemigos/destigio1.png`, `images/sprites/destigio-asalto-v1.png` | base | fallback | fallback | fallback | fallback | sin variantes propias verificadas |
| Karmilla | `images/enemigos/karmilla1.png`, `karmilla_alterada.png` | base | fallback | fallback | fallback | fallback | dos estados narrativos, no poses de combate |
| Morwena | `images/enemigos/morwena1.png` | base | fallback | fallback | fallback | fallback | sin variantes de pose verificadas |
| Troll | `images/enemigos/troll1.png` | base | fallback | fallback | fallback | fallback | guardia mecánica, sin sprite de defensa |
| Lothar | `images/sprites/lothar1.png` | base | fallback | fallback | fallback | fallback | sin variantes de pose verificadas |
| Dragón de ceniza | `images/enemigos/asalto-dragon-v1.png` | base | fallback | fallback | fallback | fallback | recurso existente; no escalarlo como pose nueva |
| Dragón de la Falla | `images/enemigos/catalogo120/dragon_falla-v1.png` | base | fallback | fallback | fallback | fallback | catálogo/bestiario, no variante de combate |
| Guardián del Códice | `images/enemigos/catalogo120/guardian_codice-v1.png` | base | fallback | fallback | fallback | fallback | catálogo/bestiario, no variante de combate |
| Lucyfer fase 3 | `images/enemigos/lucyfer-fase3.png` | original | original | fallback | fallback | fallback | conservar original según dirección de tres fases |

## Soporte aplicado

El soporte reutilizable de poses de jefe existente en `99_btm_final_poses_b.rpy`
solo usa una variante cuando hay una animación registrada con al menos dos
fotogramas reales. La capa nocturna conserva ese principio y añade un registro
de rutas candidatas: si el PNG no existe o no es cargable, se mantiene el
sprite original. No se inventan poses mediante escalado o desplazamiento.

## Piloto separado

Se revisaron `destigio1.png`, `prota1.png` y `mira_capas/base.png`. El piloto
visual de ataque de Destigio se conserva fuera del juego en
`/home/gerardo/.hermes/documentacion/braviestale-dialogos/pilotos-20261103/`.
Tiene continuidad de identidad útil como referencia, pero conserva halo/fondo y
no cumple transparencia ni continuidad de fotogramas; está **rechazado para
integración**. Lucyfer/fase 3 no se regeneró.
