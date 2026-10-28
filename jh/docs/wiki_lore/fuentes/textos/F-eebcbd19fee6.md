# Fuente F-eebcbd19fee6

[Registro de fuentes](../README.md)

**Clasificación:** Histórico: no aprobar automáticamente.

**Ruta principal:** `/media/gerardo/LINUX MINT2/skills_backup/narrativa/references/braviestale_character_arcs.md`

**SHA-256 del contenido original:** `eebcbd19fee6d5d9718c0c6c393ba7b8f0df08354092ba65c3b6f4bf33951a00`

**Copias idénticas localizadas:**

- `/media/gerardo/LINUX MINT2/skills_backup/narrativa/references/braviestale_character_arcs.md`

## Texto conservado

````text
# Braviestale Character Arcs — Narrativa Validada

## Personajes principales

### Doran (Tierra)
- **Deseo**: poder
- **Miedo**: fracasar
- **Necesidad**: aceptar limitaciones
- **Arco**: trauma del puente → separación → confrontación → reconstrucción
- **Transformación**: de hueco valiente a líder que reconoce sus límites

### Mira (Agua)
- **Deseo**: conexión
- **Miedo**: traición
- **Necesidad**: confianza en sí misma
- **Secreto**: vio venir el ataque y no dijo nada
- **Arco**: amiga leal → aliada que carga con culpa → confesión → afirmación

### Theron (Fuego/Aire)
- **Deseo**: conocimiento
- **Miedo**: ignorancia
- **Necesidad**: reconocer sus límites
- **Arco**: distancia cordial → rivalidad visible → prueba compartida → respeto mutuo
- **Motivación oculta**: busca al viajero Sable porque el Erudito Sombrio le destruyó su templo de origen

### Wren (Luz)
- **Deseo**: ayudar
- **Miedo**: ser ignorada
- **Necesidad**: ser valorada
- **Experiencia passada**: fue en Ciudadela cuando otro pueblo cayó
- **Arco**: profesional → grietas → confesión → elegido

### Elyra (Fuego/Punzante)
- **Tipo**: romance 1
- **Reglas**: no quiere ilusiones en medio de refugiados
- **Gana afinidad**: ayudar refugiados correctamente, no solo "hablar con ella"

### Sable (Aire)
- **Tipo**: romance 2, viajera
- **Misterio**: la persona que Theron busca, pero ella NO quiere ser encontrada
- **Riesgo**: el Erudito Sombrio la marca → es objetivo prioritario en clímax

## Sistema de Afinidad Oculta

### Mecánica
- Rango: 0-10
- Recalcula al consultar, no manual
- No visible al jugador

### Técnica Combinada por compañero
- 0-2 = nada
- 3-6 = básica
- 7-10 = fuerte

#### Doran: "Técnica Combinada"
- Golpe Sísmico ×1.8/6MP (básica)
- Terremoto Fraternal ×2.6/10MP (fuerte)
- **Requisito**: se desbloquea SOLO cuando Doran elige volver por su cuenta

#### Mira: "Maremoto Compartido"
- Se desbloquea cuando confiesa lo que sabía

## Contador de ESTILO_AGRESIVO

### Propósito
Determina si el don de Sombra está disponible en el tutorial

### Reglas
- FUE (golpes fuertes) = agresivo
- AGI (esquivar constante) = agresivo/rápido
- Otras opciones no cuentan

### Condición de don de Sombra
- Disponible SOLO si ESTILO_AGRESIVO >= 2
- El protag eligió lo agresivo en forja Y lo rápido en entrenamiento
- Coherente con cómo jugó el protag, no una elección suelta

## Tramos del Día (30 días)

### Estructura
- MAÑANA / TARDE / NOCHE (3-4 segmentos por día)
- Cada acción consume tramos
- Costo real de tiempo

### 4 Camas disponibles
1. Casa del prota en Aldenbrock (pre-ataque)
2. Casa de la Bruja (bosque, tras la huida)
3. Cueva tras la casa de la Bruja (descanso antes del combate)
4. Ciudad refugio: tienda de refugiados (la Ciudadela)

### Reglas
- Fuera de esas 4 camas no hay salto de tramo
- El jugador vive los tramos en orden
- Clímax (día 30) se dispara automático

## Diálogo - Reglas para Braviestale

### Formato válido
```python
# Cada línea debe mover trama o revelar algo
e "¿Sabes qué es lo peor de tener memoria?"
e "Olvidar que ya la tuve."

menu:
    "Contestar":
        # consecuencia emocional, no solo tramavales
        jump respuesta_directa
```

### Anti-patrones detectados
- Alternancia perfecta A/B/A/B
- Preguntas respondidas inmediatamente
- Diálogos que solo informen
- Falta de subtexto

## Referencias cruzadas

- Edgardoodles Patterns → `edgardoodles_patterns.md`
- Reglas de oro → `reglas-oro.md`
- Plot Generator → `scripts/plot_generator.py`
````
