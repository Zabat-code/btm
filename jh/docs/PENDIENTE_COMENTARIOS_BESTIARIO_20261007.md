# Citas del bestiario · implementadas en JH

Entrega del 7 de octubre de 2026. Solo se actualizó JH; no se reconstruyeron ni modificaron las demos Windows/Linux.

Cada compañero excepto Kael cuenta las bajas que consigue con el golpe final, por especie. Desde 20 bajas, una victoria normal puede mostrar su diálogo una sola vez por personaje y especie. Se muestra una intervención por combate. Si otro compañero quedó pendiente, una nueva baja de esa especie permite activarla en la siguiente victoria, incluso en la 21 o posterior. Los duelos no letales y los cierres del asalto no muestran estas intervenciones.

Kael escribe la descripción de la criatura. Debajo quedan las frases como citas «Frase.» — Nombre, sin otra opinión separada de Kael. Las frases no mencionan el contador ni veinte batallas. Hay frases específicas para cinco especies comunes y voces propias para los siete compañeros en las demás especies.

Los contadores y las citas se guardan en la partida. Las partidas anteriores empiezan los contadores por especie desde cero: los antiguos totales no permiten identificar qué criaturas derrotó cada compañero.

Implementación: `game/13_diario_campo.rpy`, `game/59_citas_bestiario.rpy`, integración al cierre de `game/09_combate.rpy` y presentación en `game/11_mochila.rpy`. Se adaptaron las expectativas de las pruebas anteriores a la exclusión de Kael.

Validación aislada en RenPy: golpe final, exclusión de Kael, separación de especies, ausencia de duplicados, umbral 20/21, una intervención por victoria, cita única, duelo no letal, derrota, atribución y lectura del contenido de un guardado real. Evidencia y prueba reproducible en `verificacion_citas_20261007/`. No se ha recorrido manualmente toda la campaña para esta entrega.
