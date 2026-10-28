# Prueba de escenas del puente · 10 octubre 2026

Petición vigente de Gerardo: corregir la música del combate y la distracción del troll; duelo al caer Dorian y llorar Mira; silencio musical hasta encontrar a Karmilla, con lluvia leve. Crear únicamente muestras de cómic y escena con fondo existente y cambios leves. Probar también diálogo con ambos personajes encuadrados desde el ombligo. Las imágenes y el encuadre son propuestas para revisión; no sustituyen todavía el arte ni la interfaz del juego. Solo JH; conservar demos y editor de mapas.

## Referencias revisadas y adjuntas

- Kael: `game/images/sprites/prota1.png` (1024×1536), maestro aprobado. Joven de cabello oscuro, capa verde oliva, camisa crema y cuero marrón.
- Mira: `game/images/sprites/mira_capas/base.png` (1024×1536), maestro aprobado. Cabello largo azul oscuro, flor blanca, vestido azul/crema, cinturones marrones y libro.
- Dorian: `game/images/sprites/dorian_capas/base.png` (1024×1536). Joven musculoso, cabello castaño corto, armadura de cuero y hombreras metálicas; hacha en la escena canónica.
- Lugar: `game/images/bg/bg_puente_troll.png` (1672×941). Barranco montañoso, puente de piedra, bosque y niebla; mantener acuarela y geografía.
- Enemigo: `game/images/enemigos/troll1.png`. Troll grande de piel rocosa, cabello/barba oscuros y maza de piedra.

Regla dorada leída: `docs/arte/REGLA_DORADA_IMAGENES.md`. No hacen falta emblemas para esta escena. Instrucción vigente del autor: omitir banderas, estandartes y heráldica. Dorian cae y desaparece; no se confirma su muerte. Sin cadáver, sangre, lápida ni revelación de su rescate posterior.

## 1 · Cómic

Crear una página panorámica 16:9 de cuatro viñetas claras, sin texto incrustado. Mantener los diseños y el acabado pictórico de los personajes y la acuarela del puente. Lectura izquierda a derecha, arriba abajo: Dorian atrae al troll con su hacha mientras Kael y Mira cruzan; el tablero se rompe y Dorian cae hacia la niebla, extendiendo una mano; Mira intenta alcanzarlo y Kael la sujeta; la última viñeta más grande muestra a Mira llorando y Kael sosteniéndola junto al barranco. Usar expresiones creíbles y contenidas, rostros reconocibles, sin caricatura ni erotización. El puente sigue siendo de piedra; puede tener un tablero de madera sobre el paso, acorde al texto actual. No inventar muerte ni nuevos personajes. No letras, bocadillos, interfaz, logos, emblemas o banderas. Referencias: Kael, Mira, Dorian, puente y troll.

## 2 · Fondo y personajes emocionales

Editar/componer el fondo del puente adjunto como una ilustración panorámica 16:9. Conservar puente de piedra, encuadre, bosque, barranco, paleta y acuarela. Omitir las banderas existentes y mostrar daño leve del tablero, con niebla que oculta la caída. En primer plano, Kael y Mira desde el ombligo hacia arriba, rostros grandes y fieles a los maestros, vestuario intacto. Mira llora con ojos húmedos, lágrimas visibles, labios temblorosos y mano aferrada al brazo de Kael, mirando hacia el puente. Kael contiene su propia conmoción y la sostiene con cuidado por el hombro/brazo; mira a Mira. Tarde nublada, sin tormenta ni lluvia aún. Reservar espacio visual abajo para el diálogo. Sin troll en primer plano, Dorian visible, cadáver, sangre, texto, interfaz ni heráldica. Acabado de los personajes: anime pictórico detallado y textura de las referencias; fondo acuarela.

### Variante leve de 2 (después de revisar la imagen base)

Usar la escena 2 generada como target, conservando exactamente encuadre, vestuario, escala, fondo y luz. Solo cambiar el gesto: Mira dirige ligeramente los ojos hacia Kael, sigue llorando y aprieta su mano; Kael abre apenas la boca para decir «Mira…» y baja un poco la mirada hacia ella. No hacer que sonrían ni resolver el dolor. Sin texto dibujado. Adjuntar de nuevo los maestros de Kael/Mira para mantener identidad. Este segundo estado permite probar una transición breve, sin presentarlo como animación continua.

## Diálogo · composición en Ren’Py

Comparar sprites vigentes a escala 0,40 con prueba aproximadamente 0,82–0,90, anclaje superior y Kael/interlocutor visibles a la vez. El cuadro de diálogo oculta la zona inferior alrededor del ombligo. Se usan las imágenes y callbacks reales del juego en una copia aislada. No generar rostros nuevos para esta prueba ni deformar sus proporciones.

## Audio

Reutilizar `battle_boss.ogg` y `loss_farewell.ogg`. Añadir ambiente original de lluvia suave, sin truenos, generado con ruido filtrado y gotas discretas en un bucle. La prioridad de escena debe resistir cambios de interlocutor y restauración de música tras combate. La lluvia comienza donde el guion ya anuncia lluvia; el silencio musical abarca también los cuervos anteriores a Karmilla. Limpiar la prioridad al encontrar a Karmilla y al salir por derrota.
