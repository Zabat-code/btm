# Revisión de sprites temporales — 2026-11-02

Fuente de identidad y nodo: `QUEUE.json` de `sprites-temporales-20261101`, contrastado con las solicitudes/dialogue del lote. Fuente visual: `comparativa-pendientes-20261102.jpg` y referencias del mismo directorio. Los originales permanecen intactos fuera del workspace; las incorporaciones son copias nuevas en `jh/game/images/sprites/vecinos_20261031/`.

## Resultado

| ID | Nombre | Nodo | Resultado | Origen SHA-256 | Destino SHA-256 |
|---|---|---|---|---|---|
| `vec_lum_taren` | Lázaro | `lum_cementerio` | integrado temporal; identidad/nodo inequívocos, figura completa, RGBA con alpha útil | `c15cda207a6a3a8253eab2969e7f9190d8a727a1b49df2345ae0986f8d5cc4eb` | igual |
| `vec_lum_tiria` | Allegra | `lumenia` | integrado temporal; identidad/nodo inequívocos, figura completa, RGBA con alpha útil | `e81e0b5c1e9c35c7b461c95ed74e892c84209de8163cf0fd8000e3fc6884749d` | igual |
| `vec_lum_uria` | Leticia | `lum_herreria` | integrado temporal; identidad/nodo inequívocos, figura completa, RGBA con alpha útil | `d3330648269b04ed9e45aa6329e5869c5998838a5bd63ec12ed017a010a33aef` | igual |
| `vec_rov_ada` | Úrsula | `rov_registro` | integrado temporal; figura completa, manos vacías, RGBA alpha 0–254, acabado consistente | `7d9f77cda1fa9982ab683da6328afb21c5a0ff4fe4d17381961cce33b35d21ca` | igual |
| `vec_rov_belda` | Eloísa | `rov_camino` | integrado temporal; figura completa, atuendo de arriera coherente, RGBA alpha 0–254 | `8eac8dd2597497a7d93b3f2940613e7c04f447163482de865b295357d3430419` | igual |
| `vec_rov_cair` | Lope | `rov_templo_tierra` | integrado temporal; figura completa, vestuario/oficio coherentes, RGBA alpha 0–254 | `e88bc9563e9f3b7b7f31a1af3c7f0b94adec082ab5e3363d45bdcdcd9445a66b` | igual |
| `vec_rov_dava` | Lourdes | `rov_casa_wren` | integrado temporal; figura completa, separación limpia, RGBA alpha 0–254 | `904640718d7c9d890635fe4d3cd4d0dc387c662ba27642fbed38dfcce85fa7d9` | igual |
| `vec_rov_enia` | Jimena | `caleta_rovena` | integrado temporal; figura completa, delantal/oficio coherentes, RGBA alpha 0–254 | `a10e3ce44df2409e19ab32c85a5fcc04db3cdd07defa68cd517364153653dfa9` | igual |
| `vec_rov_ilan` | Quintín | `rov_casa_wren` | integrado temporal; figura completa, rol de cuidador legible, RGBA alpha 0–254 | `5b8333dd8f0301f38f99e618f0b43610d3ccdf2b874cc0460ed0547628e51702` | igual |
| `vec_rov_irsa` | Beatriz | `rov_embarcadero` | integrado temporal; figura completa, acabado consistente, RGBA alpha 0–254 | `c710f8d7168786d7ee059029e0808a4451dd2cb0a936de312a75b169f0ec2706` | igual |
| `vec_rov_luria` | Pilar | `rov_templo_tierra` | integrado temporal; figura completa, vestuario/oficio coherentes, RGBA alpha 0–254 | `a2e929935a002cb27fc5cca83516233b6de25b51255549ca59b4c557e236067e` | igual |

## Exclusiones

| ID | Nombre | Motivo |
|---|---|---|
| `vec_rov_fedir` | Beltrán | excluido: plancha muestra fondo blanco opaco; archivo RGB, sin canal alpha (`14e281eac0bc4c1d00303aabc9f7a695be77e8096068aa1929d3dbe1b82aa414`). Original intacto. |
| `vec_rov_haden` | Teobaldo | excluido: plancha muestra fondo blanco opaco; archivo RGB, sin canal alpha (`0a8a41ca8f43b5ad995c7c9375da86512eb24abd575aa3dff12b8653cab048a3`). Original intacto. |
| `vec_rov_len` | Sancho | excluido: plancha muestra fondo blanco opaco; archivo RGB, sin canal alpha (`f482551087aa7e72412cb4b1ff4a1b76e7766d0b785a763f2345b2980c99c60c`). Original intacto. |

Registro aplicado en `jh/game/99_vecinos_arte_20261031.rpy`; no se modificó `QUEUE.json`. No hubo sobrescrituras ni borrados. La prueba nativa aislada no se ejecutó porque no se encontró un runtime Ren'Py disponible en el workspace; se verificaron sintaxis del registro, existencia de las rutas, dimensiones RGBA/alpha y hash origen/destino.
