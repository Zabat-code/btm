# Fuente F-94cffba945b7

[Registro de fuentes](../README.md)

**Clasificación:** Histórico: no aprobar automáticamente.

**Ruta principal:** `/media/gerardo/LINUX MINT2/skills_backup/narrativa/references/braviestale_mechanics.md`

**SHA-256 del contenido original:** `94cffba945b73831b26fa709e4435bcf9cbbd69c9f1b9c8bf22d40d9606172b3`

**Copias idénticas localizadas:**

- `/media/gerardo/LINUX MINT2/skills_backup/narrativa/references/braviestale_mechanics.md`

## Texto conservado

````text
# Braviestale Mechanics - Sistema de Juego

## Sistema de Afinidad Oculta

### Mecánica
- Rango: 0-10
- Recalcula al consultar, no manual
- No visible al jugador

### Técnica Combinada por compañero
- 0-2 = nada
- 3-6 = básica
- 7-10 = fuerte

### Ejemplos
**Doran**: "Terremoto Fraternal" ×2.6/10MP (fuerte)
- Requisito: SOLO cuando Doran elige volver por su cuenta

**Mira**: "Maremoto Compartido"
- Se desbloquea cuando confiesa lo que sabía

## Contador de ESTILO_AGRESIVO

### Propósito
Determina si el don de Sombra está disponible en el tutorial.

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

## Don de Personajes (6 tipos)

| Don | Personajes | Uso |
|-----|------------|-----|
| Agua | Mira | Curación, control de humedad |
| Fuego | Theron | Daño directo, llama |
| Tierra | Doran | Defensa, tierra |
| Aire | Sable | Movilidad, velocidad |
| Sombra | Erudito Sombrio | Corrupción, invisibilidad |
| Luz | Wren | Sanación, purificación |

## Armas (6 tipos)
- Corte
- Punzante
- Impacto
- Proyectil
- Magia (dones)

## Sistema de Diálogo - Braviestale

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
````
