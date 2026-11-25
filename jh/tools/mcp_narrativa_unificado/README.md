# MCP unificado de narrativa (`narrativa-jh`)

Un solo servidor MCP para el proyecto JH, que envuelve dos servidores que ya
existían sin copiar su código:

| Backend | Archivo | Aporta |
| --- | --- | --- |
| `renpy` | `../mcp_narrativa_renpy/server.py` | Análisis estático del código Ren'Py: labels, saltos rotos, sprites, banderas, combate. Solo lectura. |
| `hermes` | `.../hermes-story/scripts/story_mcp.py` | Lore y canon en SQLite: fichas, wiki, contexto de escena, auditoría de borradores. |

Total: 27 herramientas + 2 recursos (`renpy://resumen`, `story://resumen`).

## Reglas

- Los backends se cargan una sola vez al arrancar. Si uno falla (por ejemplo el
  disco no está montado), el servidor sigue sirviendo el otro y lo reporta en
  `instructions` y en las llamadas afectadas.
- `listar_personajes` existe en ambos backends. La versión del código Ren'Py
  conserva el nombre; la del lore se expone como **`lore_listar_personajes`**.
  Cualquier choque futuro recibe el prefijo `lore_` y avisa por `stderr`.
- La herramienta `recargar` (lore) reindexa la wiki: es la única que escribe.

## Configuración

```jsonc
{
  "mcp": {
    "servers": {
      "narrativa-jh": {
        "type": "local",
        "command": ["python3", ".../jh/tools/mcp_narrativa_unificado/server.py"]
      }
    }
  }
}
```

Variables de entorno:

| Variable | Por defecto |
| --- | --- |
| `RENPY_PROJECT` | la raíz `jh` (dos niveles arriba de este archivo) |
| `RENPY_MCP_SERVER` | `../mcp_narrativa_renpy/server.py` |
| `HERMES_MCP_SERVER` | `/media/gerardo/1C02208A02206ACA2/Braviestale/05-herramientas/hermes-story/scripts/story_mcp.py` |
| `STORY_DB` | el que calcula `story_mcp.py` (`hermes-story/db/story.sqlite`) |

## Diagnóstico

```sh
python3 server.py --check   # qué backends y herramientas cargaron
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 server.py
```
