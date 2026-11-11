# 10 · Reclutamiento y desarrollo de relaciones (lógica de simulador de citas)

[Índice](../00_indice.md) · Revisión: 31 octubre 2026

**Estado:** PROPUESTA / BORRADOR. No es canon. Los diálogos son borradores.

**Problema que resuelve:** hoy el romance está desbalanceado (Mira se lleva casi todo el foco) y los reclutamientos de Elyra y Sable son poco lógicos. Esta propuesta crea dinámicas de relación **variadas y con lógica de mundo** para Elyra, Sable, Mira y Wren, y corrige el texto de Elyra que rompía la cuarta pared.

---

## 1. Marco general: la lógica de los simuladores de citas

**Propuesta:** copiar la *estructura*, no el tono. Lo que funciona en los *dating sims* y se puede trasladar:

| Elemento del dating sim | Adaptación a Braviestale |
|---|---|
| Horario diario del personaje | Ya existe en las fichas (mañana/tarde/noche). Se usa como ancla. |
| Acción repetible de "pasar tiempo" | Gastar una **tanda/franja libre** con un personaje en su rutina. |
| Regalo/favor | Ayudar con una tarea concreta del personaje (no "regalar objeto genérico"). |
| Afecto incremental | La afinidad ya existe (`game/06_afinidad.rpy`); estas interacciones la alimentan. |
| "Evento" de relación | Una escena pequeña que se desbloquea por acumulación, no un evento único. |

**Regla:** la relación **no es una cita formal**, es **estar presente en la vida del otro**. Cada personaje tiene un "día a día" distinto, y Kael se integra a él.

---

## 2. Elyra — reclutamiento por "escapar del servicio" (antes de reclutarla)

**Contexto:** Elyra es la última reclutable. Está **de turno/guardia** (servicio), aburrida. Su reclutamiento no es "te sigo porque sí", sino que nace de una complicidad: Kael la ayuda a escaquearse del trabajo, y esa confianza repetida construye el vínculo.

**Corrección del texto de reclutamiento:** el texto actual de Elyra pide "tener a cada miembro jugable por nombre", lo que rompe la cuarta pared (nombra a los personajes como si Elyra conociera la lista de integrantes). Se propone una condición diegética:

> **Elyra:** —Me uniré si armas un grupo de seis. Mientras más gente, mejor. *(sonríe)* —Sola me aburro.

**Por qué funciona:** encaja con Elyra (hedonista y sociable: "más gente = más aventura"), no con una lista de nombres. La condición es diegética y, además, refuerza que es la última reclutable: su llegada completa el grupo.

**Mecánica propuesta:** interacción repetible en 3 tandas. Cada vez, Kael reporta un "problema" y Elyra se ofrece a revisarlo (para escabullirse). Los guardias reaccionan distinto cada vez. A la tercera, el guardia ya lo sabe y la cubre con cariño.

### 2.1 Primera vez

> **Elyra** *(de guardia, bostezando, al ver a Kael):* —Psst. Tú. ¿Me haces un favor? Di que hay un problema en el muro sur. Yo me ofrezco a revisarlo. *(baja la voz)* —Tú no mires.

> **Kael** *(opción):*
> - **Ayudarla** — *(reporta al guardia)*
> - **Rechazar** — "¿Y si te descubren?"

> **Guardia 1** *(si Kael ayuda):* —¿Un problema en el muro sur? Está bien, que Elyra lo revise. *(asiente con aprobación)* —Esa chica nunca descansa.

> **Acotación:** Elyra se escabulle. Vuelve un rato después, con mejor ánimo.

> **Elyra:** —Gracias. *(sonríe)* —Te debo una.

### 2.2 Segunda vez

> **Elyra** *(otra vez de guardia, guiñando un ojo):* —Otra vez. Di que hay algo en la torre oeste. *(se estira)* —Prometo que esta es la última.

> **Guardia 2** *(si Kael ayuda):* —¿Otra vez? El muro sur fue ayer. *(se rasca la cabeza)* —Eh, qué importa. Elyra es de fiar.

> **Acotación:** Elyra se escabulle de nuevo. El guardia se queda con una ceja levantada, pero no dice nada.

### 2.3 Tercera vez (el guardia ya sabe)

> **Elyra:** —Una más. *(sonríe con descaro)* —Di lo de la cisterna.

> **Guardia 3** *(lo detiene con la mano, sin inmutarse):* —…Elyra. *(la llama, cansado pero cariñoso)* —Sé que no irás a trabajar. Solo dime que te vas por ahí y quieres que te cubra.

> **Elyra:** *(abre la boca, luego sonríe)*

> **Guardia 3:** —Y tráeme algo de comer de paso. Lo de siempre.

> **Elyra** *(al guardia, ya andando):* —Tranquilo, te traigo lo de siempre.

**Efecto:** el jugador ve que Elyra **es querida** en su entorno (los guardias la cubren, no la delatan), y que su carisma es real. El reclutamiento se siente ganado por complicidad, no por un botón.

**Gancho de arco:** Elyra vive esquivando el trabajo (el deber) igual que esquiva las raíces. Su arco es aprender a **quedarse**.

---

## 3. Sable — reclutamiento (Coliseo) y entrenamiento

### 3.1 La batalla del Coliseo (la "puerta" difícil)

**Contexto:** Sable es medio difícil de reclutar porque su prueba es **una pelea casi como premio del Coliseo**: no basta con pedírselo, hay que ganárselo.

> **Sable:** —¿Quieres que me una? Demuéstralo. *(señala la arena)* —En el Coliseo, uno no pide compañía. La gana.

**Mecánica propuesta:** combate contra Sable (o junto a ella) en el Coliseo. Si Kael gana (o aguanta lo suficiente), Sable reconoce su valor.

> **Sable** *(tras el combate, jadeando, con una sonrisa de respeto):* —Nada mal. *(se limpia el sudor)* —Está bien. Me uno. Pero no esperes que te siga el ritmo a un cobarde.

### 3.2 Entrenamiento por las tardes (para conocerla)

**Contexto:** para conocer a Sable, Kael puede pedirle **una tanda de entrenamiento por la tarde**. Es su forma de conversar: la pelea.

> **Kael:** —¿Entrenamos esta tarde?

> **Sable:** —¿Tú y yo? *(lo evalúa)* —Eres más divertido que un saco de arena. Acepto.

> **Acotación:** El entrenamiento es un sparring. Entre golpes, Sable suelta cosas sin darse cuenta.

> **Sable** *(durante el combate):* —Aprieta el codo. *(golpe)* —No pienses tanto. *(esquiva)* —Así no se agarra. *(la voz se le suaviza un instante)* —…Así se sobrevive.

**Efecto:** la afinidad con Sable crece **haciendo**, no hablando. El respeto es su lenguaje.

---

## 4. Mira — citas triviales (ayudar con cosas)

**Contexto:** el romance con Mira no debe ser un gran gesto, sino **compañía en lo cotidiano**. Kael la ayuda con sus tareas.

**Ejemplos de "citas" triviales:**

### 4.1 Ordenar suministros médicos

> **Mira:** —¿Me ayudas a separar estas hierbas? *(señala)* —Las secas van aquí, las frescas allá. Y no confundas la raíz amarga con la dulce, que ya lo hiciste una vez.

> **Kael** *(opción):*
> - **(Hacerlo bien)** — *(separa con cuidado)*
> - **(Bromear)** — "La última vez no fue mi culpa."

> **Mira** *(si bromear):* —Claro que no. *(sonríe)* —Fue culpa de que "parecían iguales". *(pausa)* —Eres un desastre. Pero un desastre útil.

### 4.2 Repartir comida a los refugiados

> **Mira:** —Sostén esto. *(le pasa una olla)* —Y no mires la cantidad: reparte igual para todos, aunque el último se quede con lo justo.

> **Acotación:** Trabajan en silencio un rato, hombro con hombro.

> **Mira** *(al final):* —Gracias. *(lo mira)* —No es glamuroso, pero es lo que hay que hacer. Me alegra que estés aquí.

**Efecto:** el vínculo con Mira se construye en la **tarea compartida**, no en la escena romántica.

---

## 5. Wren — seguirla en su día a día

**Contexto:** Wren en sus ratos libres hace quehaceres y varias cosas. Kael la sigue en su rutina. Ella al principio lo tolera, luego lo acepta.

### 5.1 Lavar/vendar (quehacer)

> **Wren:** —¿Me sigues? *(no se detiene)* —Si vas a estar aquí, sirve para algo. Toma, dobla estas vendas.

> **Acotación:** Kael la sigue mientras ella ordena, lava, revisa hierbas.

> **Wren** *(sin mirarlo):* —La gente cree que curar es épico. La mitad es lavar. La otra mitad es convencer a alguien de que no se arranque los puntos.

### 5.2 Visita a Ralf

> **Acotación:** Wren va a ver a Ralf. Esta vez, permite que Kael la acompañe.

> **Wren** *(en la puerta, más suave):* —No hables de la herida. Él ya sabe. *(pausa)* —Solo… sé normal.

> **Acotación:** Dentro, Wren es otra persona: más tranquila, más joven.

> **Ralf** *(si se desarrolla):* —¿Trajiste a tu amigo? *(sonríe)* —La que siempre dice que no necesita a nadie, trajo a alguien.

> **Wren** *(se sonroja apenas, recompuesta):* —Cállate y toma tu medicina.

**Efecto:** seguir a Wren revela su faceta privada. El romance (si lo hay) nace de **verla entera**, no de un cumplido.

---

## 6. Resumen de la propuesta

| Personaje | Mecánica de relación | Tono |
|---|---|---|
| Elyra | Texto corregido (grupo de seis) + escapar del servicio (3 tandas) | Complicidad, carisma |
| Sable | Coliseo (puerta) + entrenamiento | Respeto ganado por capacidad |
| Mira | Ayudar con tareas cotidianas | Compañía en lo ordinario |
| Wren | Seguirla en su día a día | Ver su faceta privada |

## 7. Decisiones de Gerardo pendientes

1. Aprobar el reclutamiento de Elyra por "escapar del servicio" (3 tandas).
2. Aprobar el nuevo texto de Elyra ("grupo de seis", sin nombres).
3. Confirmar si el combate del Coliseo es contra Sable o junto a ella.
4. Aprobar el entrenamiento por las tardes como interacción repetible.
5. Confirmar que las "citas" de Mira y Wren alimentan afinidad existente (no un sistema nuevo).
6. Traducción ES/EN y adaptación `.rpy`.
