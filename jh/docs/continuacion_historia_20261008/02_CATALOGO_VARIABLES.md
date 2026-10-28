# Catálogo estático de variables y referencias

[Inicio](README.md)

Declaraciones encontradas, no estado de una partida. Una clave puede existir aunque no tenga un default propio. El inventario JSON conserva expresiones y todas las referencias; no interpreta claves dinámicas.

## Variables declaradas con default

| Variable | Valor inicial resumido | Fuente |
|---|---|---|
| `audio_scene_stack` | `[]` | [00_audio.rpy:7](../../game/00_audio.rpy#L7) |
| `audio_scene_music` | `None` | [00_audio.rpy:8](../../game/00_audio.rpy#L8) |
| `audio_pistas_escuchadas` | `[]` | [00_audio.rpy:9](../../game/00_audio.rpy#L9) |
| `audio_dialogue_active` | `False` | [00_audio.rpy:10](../../game/00_audio.rpy#L10) |
| `audio_dialogue_npc` | `None` | [00_audio.rpy:11](../../game/00_audio.rpy#L11) |
| `audio_requested` | `{}` | [00_audio.rpy:12](../../game/00_audio.rpy#L12) |
| `player_name` | `"Kael"` | [00_core.rpy:15](../../game/00_core.rpy#L15) |
| `player_don` | `None` | [00_core.rpy:16](../../game/00_core.rpy#L16) |
| `arma_elegida` | `"manolimpia"` | [00_core.rpy:17](../../game/00_core.rpy#L17) |
| `fuerza` | `1` | [00_core.rpy:20](../../game/00_core.rpy#L20) |
| `defensa` | `1` | [00_core.rpy:21](../../game/00_core.rpy#L21) |
| `agilidad` | `1` | [00_core.rpy:22](../../game/00_core.rpy#L22) |
| `vitalidad` | `1` | [00_core.rpy:23](../../game/00_core.rpy#L23) |
| `intelecto` | `1` | [00_core.rpy:24](../../game/00_core.rpy#L24) |
| `sabiduria` | `1` | [00_core.rpy:25](../../game/00_core.rpy#L25) |
| `percepcion` | `1` | [00_core.rpy:26](../../game/00_core.rpy#L26) |
| `suerte` | `1` | [00_core.rpy:27](../../game/00_core.rpy#L27) |
| `carisma` | `1` | [00_core.rpy:28](../../game/00_core.rpy#L28) |
| `voluntad` | `1` | [00_core.rpy:29](../../game/00_core.rpy#L29) |
| `nivel` | `1` | [00_core.rpy:32](../../game/00_core.rpy#L32) |
| `exp_actual` | `0` | [00_core.rpy:33](../../game/00_core.rpy#L33) |
| `puntos_stat` | `0` | [00_core.rpy:34](../../game/00_core.rpy#L34) |
| `oro` | `0` | [00_core.rpy:37](../../game/00_core.rpy#L37) |
| `inventario` | `{` | [00_core.rpy:38](../../game/00_core.rpy#L38) |
| `recursos_party` | `{}` | [00_core.rpy:53](../../game/00_core.rpy#L53) |
| `manual_leido` | `[]` | [00_core.rpy:54](../../game/00_core.rpy#L54) |
| `tutorial_guiado` | `False` | [00_core.rpy:55](../../game/00_core.rpy#L55) |
| `party_activa` | `[]` | [00_core.rpy:58](../../game/00_core.rpy#L58) |
| `party_reserva` | `[]` | [00_core.rpy:59](../../game/00_core.rpy#L59) |
| `afinidad` | `{` | [00_core.rpy:62](../../game/00_core.rpy#L62) |
| `romance_state` | `{` | [00_core.rpy:72](../../game/00_core.rpy#L72) |
| `heartbroken` | `{` | [00_core.rpy:81](../../game/00_core.rpy#L81) |
| `arc_stage` | `{` | [00_core.rpy:89](../../game/00_core.rpy#L89) |
| `caidos` | `{}` | [00_core.rpy:99](../../game/00_core.rpy#L99) |
| `DIARIO_EVENTOS` | `[]` | [00_core.rpy:102](../../game/00_core.rpy#L102) |
| `diario_objetivo_principal` | `{` | [00_core.rpy:103](../../game/00_core.rpy#L103) |
| `diario_misiones_secundarias` | `{}` | [00_core.rpy:109](../../game/00_core.rpy#L109) |
| `dia` | `1` | [00_core.rpy:112](../../game/00_core.rpy#L112) |
| `bloque` | `"mañana"` | [00_core.rpy:113](../../game/00_core.rpy#L113) |
| `current_node` | `"forja"` | [00_core.rpy:114](../../game/00_core.rpy#L114) |
| `nodos_visitados` | `["forja"]` | [00_core.rpy:115](../../game/00_core.rpy#L115) |
| `tinte_luz` | `0` | [00_core.rpy:118](../../game/00_core.rpy#L118) |
| `tinte_sombra` | `0` | [00_core.rpy:119](../../game/00_core.rpy#L119) |
| `contador_agresivo` | `0` | [00_core.rpy:120](../../game/00_core.rpy#L120) |
| `contador_tranquilo` | `0` | [00_core.rpy:121](../../game/00_core.rpy#L121) |
| `contador_noble` | `0` | [00_core.rpy:122](../../game/00_core.rpy#L122) |
| `tutorial_decisiones_hechas` | `0` | [00_core.rpy:123](../../game/00_core.rpy#L123) |
| `tutorial_enemigos_matados` | `0` | [00_core.rpy:124](../../game/00_core.rpy#L124) |
| `tutorial_completo` | `False` | [00_core.rpy:125](../../game/00_core.rpy#L125) |
| `mision_lobos` | `False` | [00_core.rpy:128](../../game/00_core.rpy#L128) |
| `lobos_matados` | `0` | [00_core.rpy:129](../../game/00_core.rpy#L129) |
| `misiones_activas` | `[]` | [00_core.rpy:130](../../game/00_core.rpy#L130) |
| `misiones_completadas` | `[]` | [00_core.rpy:131](../../game/00_core.rpy#L131) |
| `dorian_reto_estado` | `"no_iniciado"` | [00_core.rpy:132](../../game/00_core.rpy#L132) |
| `dorian_goblins_matados` | `0` | [00_core.rpy:133](../../game/00_core.rpy#L133) |
| `dorian_goblins_final` | `0` | [00_core.rpy:134](../../game/00_core.rpy#L134) |
| `nivel_arma` | `{` | [00_core.rpy:137](../../game/00_core.rpy#L137) |
| `bestiario_descubiertos` | `{}` | [00_core.rpy:141](../../game/00_core.rpy#L141) |
| `bestiario_analizados` | `{}` | [00_core.rpy:142](../../game/00_core.rpy#L142) |
| `bestiario_derrotados` | `{}` | [00_core.rpy:143](../../game/00_core.rpy#L143) |
| `estados_party` | `{` | [00_core.rpy:144](../../game/00_core.rpy#L144) |
| `tecnicas_desbloqueadas` | `[]` | [00_core.rpy:149](../../game/00_core.rpy#L149) |
| `eventos_stat_descubiertos` | `[]` | [00_core.rpy:150](../../game/00_core.rpy#L150) |
| `combates_ganados` | `0` | [00_core.rpy:151](../../game/00_core.rpy#L151) |
| `ultima_recompensa_oro` | `0` | [00_core.rpy:152](../../game/00_core.rpy#L152) |
| `dias_sin_dormir` | `0` | [00_core.rpy:156](../../game/00_core.rpy#L156) |
| `ultima_noche_dormida` | `1` | [00_core.rpy:157](../../game/00_core.rpy#L157) |
| `fatiga_nivel` | `0` | [00_core.rpy:158](../../game/00_core.rpy#L158) |
| `muertes_recientes` | `0` | [00_core.rpy:159](../../game/00_core.rpy#L159) |
| `victorias_recientes` | `0` | [00_core.rpy:160](../../game/00_core.rpy#L160) |
| `ajuste_dificultad` | `0   # -1 ayuda suave, 0 normal, +1 presión` | [00_core.rpy:161](../../game/00_core.rpy#L161) |
| `maestria_personajes` | `{` | [00_core.rpy:162](../../game/00_core.rpy#L162) |
| `definitivas_desbloqueadas` | `[]` | [00_core.rpy:166](../../game/00_core.rpy#L166) |
| `ultima_tabla_loot` | `[]` | [00_core.rpy:167](../../game/00_core.rpy#L167) |
| `crafting_descubierto` | `[]` | [00_core.rpy:168](../../game/00_core.rpy#L168) |
| `flags` | `{` | [00_core.rpy:171](../../game/00_core.rpy#L171) |
| `gameshark_god_mode` | `False` | [00_dev_flags.rpy:2](../../game/00_dev_flags.rpy#L2) |
| `gameshark_one_hit` | `False` | [00_dev_flags.rpy:3](../../game/00_dev_flags.rpy#L3) |
| `gameshark_no_encounters` | `False` | [00_dev_flags.rpy:4](../../game/00_dev_flags.rpy#L4) |
| `gameshark_bypass_locks` | `False` | [00_dev_flags.rpy:5](../../game/00_dev_flags.rpy#L5) |
| `gameshark_no_fatigue` | `False` | [00_dev_flags.rpy:6](../../game/00_dev_flags.rpy#L6) |
| `gameshark_qa_results` | `[]` | [00_dev_flags.rpy:7](../../game/00_dev_flags.rpy#L7) |
| `combate_actual` | `None` | [09_combate.rpy:7](../../game/09_combate.rpy#L7) |
| `mochila_tab` | `"inventario"` | [11_mochila.rpy:7](../../game/11_mochila.rpy#L7) |
| `armas_poseidas` | `[]` | [12_encargos_equipo.rpy:2](../../game/12_encargos_equipo.rpy#L2) |
| `entregas_mira` | `[]` | [12_encargos_equipo.rpy:3](../../game/12_encargos_equipo.rpy#L3) |
| `bajas_por_personaje` | `{}` | [13_diario_campo.rpy:2](../../game/13_diario_campo.rpy#L2) |
| `bajas_por_especie` | `{}` | [13_diario_campo.rpy:3](../../game/13_diario_campo.rpy#L3) |
| `citas_bestiario` | `{}` | [13_diario_campo.rpy:4](../../game/13_diario_campo.rpy#L4) |
| `frases_bajas_dichas` | `[]` | [13_diario_campo.rpy:5](../../game/13_diario_campo.rpy#L5) |
| `frases_bajas_pendientes` | `[]` | [13_diario_campo.rpy:6](../../game/13_diario_campo.rpy#L6) |
| `bestiario_theron` | `{}` | [13_diario_campo.rpy:7](../../game/13_diario_campo.rpy#L7) |
| `bestiario_encuentros` | `{}` | [13_diario_campo.rpy:8](../../game/13_diario_campo.rpy#L8) |
| `dones_presentados` | `[]` | [20_presentacion_don.rpy:2](../../game/20_presentacion_don.rpy#L2) |
| `tutorial_objetos_recuperados` | `[]` | [24_tutorial_pertenencias.rpy:5](../../game/24_tutorial_pertenencias.rpy#L5) |
| `tutorial_objetos_devueltos` | `[]` | [24_tutorial_pertenencias.rpy:6](../../game/24_tutorial_pertenencias.rpy#L6) |
| `espiritus_derrotados` | `{` | [26_templos_elementales.rpy:8](../../game/26_templos_elementales.rpy#L8) |
| `deidades_postgame_derrotadas` | `{` | [26_templos_elementales.rpy:11](../../game/26_templos_elementales.rpy#L11) |
| `huida_paso` | `0` | [29_nodos_historia.rpy:1](../../game/29_nodos_historia.rpy#L1) |
| `huida_regresos` | `0` | [29_nodos_historia.rpy:2](../../game/29_nodos_historia.rpy#L2) |
| `huida_sin_regreso` | `False` | [29_nodos_historia.rpy:3](../../game/29_nodos_historia.rpy#L3) |
| `karmilla_tanda` | `"cena"` | [29_nodos_historia.rpy:4](../../game/29_nodos_historia.rpy#L4) |
| `karmilla_temas` | `[]` | [29_nodos_historia.rpy:5](../../game/29_nodos_historia.rpy#L5) |
| `dia_ciudadela` | `1` | [31_ciudadela_dialogos.rpy:7](../../game/31_ciudadela_dialogos.rpy#L7) |
| `gremio_encargos` | `{}` | [32_irene_gremio.rpy:2](../../game/32_irene_gremio.rpy#L2) |
| `coliseo_pruebas_ganadas` | `[]` | [34_misiones_arcos_ciudadela.rpy:1](../../game/34_misiones_arcos_ciudadela.rpy#L1) |
| `ultima_batalla_huida` | `False` | [35_ajustes_sin_arte.rpy:2](../../game/35_ajustes_sin_arte.rpy#L2) |
| `equipo_antes_wren` | `[]` | [35_ajustes_sin_arte.rpy:3](../../game/35_ajustes_sin_arte.rpy#L3) |
| `reserva_antes_wren` | `[]` | [35_ajustes_sin_arte.rpy:4](../../game/35_ajustes_sin_arte.rpy#L4) |
| `armas_equipo` | `{}` | [35_ajustes_sin_arte.rpy:5](../../game/35_ajustes_sin_arte.rpy#L5) |
| `bolsa_ingredientes_wren` | `{}` | [35_ajustes_sin_arte.rpy:278](../../game/35_ajustes_sin_arte.rpy#L278) |
| `fugitivo_estado` | `"sin_aceptar"` | [37_coliseo_fugitivo.rpy:2](../../game/37_coliseo_fugitivo.rpy#L2) |
| `fugitivo_identidad` | `False` | [37_coliseo_fugitivo.rpy:3](../../game/37_coliseo_fugitivo.rpy#L3) |
| `fugitivo_reencuentro` | `False` | [37_coliseo_fugitivo.rpy:4](../../game/37_coliseo_fugitivo.rpy#L4) |
| `bardo_estado` | `"sin_ayuda"` | [38_bardo_memoria.rpy:2](../../game/38_bardo_memoria.rpy#L2) |
| `bardo_pistas` | `[]` | [38_bardo_memoria.rpy:3](../../game/38_bardo_memoria.rpy#L3) |
| `bardo_lugares_comentados` | `[]` | [38_bardo_memoria.rpy:4](../../game/38_bardo_memoria.rpy#L4) |
| `bardo_fecha_concierto` | `None` | [38_bardo_memoria.rpy:5](../../game/38_bardo_memoria.rpy#L5) |
| `bardo_concierto_realizado` | `False` | [38_bardo_memoria.rpy:6](../../game/38_bardo_memoria.rpy#L6) |
| `bardo_pieza` | `None` | [38_bardo_memoria.rpy:7](../../game/38_bardo_memoria.rpy#L7) |
| `dia_ballenar` | `1` | [40_puerto_ballenar.rpy:7](../../game/40_puerto_ballenar.rpy#L7) |
| `dia_aldenbrock` | `1` | [41_regreso_aldenbrock.rpy:4](../../game/41_regreso_aldenbrock.rpy#L4) |
| `asalto` | `{}` | [46_asalto_ciudadela.rpy:2](../../game/46_asalto_ciudadela.rpy#L2) |
| `asalto_contexto_dano` | `"directo"` | [46_asalto_ciudadela.rpy:3](../../game/46_asalto_ciudadela.rpy#L3) |
| `asalto_gorrak_temporal` | `False` | [46_asalto_ciudadela.rpy:4](../../game/46_asalto_ciudadela.rpy#L4) |
| `demo_limite_ciudadela` | `True` | [46_asalto_ciudadela.rpy:5](../../game/46_asalto_ciudadela.rpy#L5) |
| `perrin_lia_encuentros` | `0` | [57_eventos_secundarios_v2.rpy:4](../../game/57_eventos_secundarios_v2.rpy#L4) |
| `perrin_lia_separados` | `False` | [57_eventos_secundarios_v2.rpy:5](../../game/57_eventos_secundarios_v2.rpy#L5) |
| `kael_liderazgo` | `0` | [57_eventos_secundarios_v2.rpy:6](../../game/57_eventos_secundarios_v2.rpy#L6) |
| `bosque_escalon_desbloqueado` | `0` | [59_bosque_escalones.rpy:2](../../game/59_bosque_escalones.rpy#L2) |
| `reparto_conversacion` | `[]` | [59_dialogos_visibles.rpy:2](../../game/59_dialogos_visibles.rpy#L2) |
| `imagenes_conversacion` | `{}` | [59_dialogos_visibles.rpy:3](../../game/59_dialogos_visibles.rpy#L3) |
| `posiciones_conversacion` | `{}` | [59_dialogos_visibles.rpy:4](../../game/59_dialogos_visibles.rpy#L4) |
| `puesta_dialogo` | `{}` | [59_dialogos_visibles.rpy:5](../../game/59_dialogos_visibles.rpy#L5) |
| `kael_presente_dialogo` | `True` | [59_dialogos_visibles.rpy:6](../../game/59_dialogos_visibles.rpy#L6) |
| `silvan_etapa` | `0` | [59_escolta_silvan.rpy:2](../../game/59_escolta_silvan.rpy#L2) |
| `silvan_postura` | `None` | [59_escolta_silvan.rpy:3](../../game/59_escolta_silvan.rpy#L3) |
| `historial_nodos_recorridos` | `[]` | [59_mapa_cierres.rpy:2](../../game/59_mapa_cierres.rpy#L2) |
| `ultimo_nodo_registrado` | `None` | [59_mapa_cierres.rpy:3](../../game/59_mapa_cierres.rpy#L3) |
| `milo_tratamiento` | `"sin_aceptar"` | [59_orfanato_historias.rpy:7](../../game/59_orfanato_historias.rpy#L7) |
| `pan_orfanato` | `"sin_aceptar"` | [59_orfanato_historias.rpy:8](../../game/59_orfanato_historias.rpy#L8) |
| `tonico_nessa_estado` | `"sin_aceptar"` | [59_tonicos_nessa.rpy:2](../../game/59_tonicos_nessa.rpy#L2) |
| `tonico_nessa_ents` | `0` | [59_tonicos_nessa.rpy:3](../../game/59_tonicos_nessa.rpy#L3) |
| `postgame_activado` | `False` | [70_postgame_veltes.rpy:7](../../game/70_postgame_veltes.rpy#L7) |
| `bunker_veltes_abierto` | `False` | [70_postgame_veltes.rpy:8](../../game/70_postgame_veltes.rpy#L8) |
| `robots_derrotados` | `0` | [70_postgame_veltes.rpy:9](../../game/70_postgame_veltes.rpy#L9) |
| `criogenizados_encontrados` | `0` | [70_postgame_veltes.rpy:10](../../game/70_postgame_veltes.rpy#L10) |
| `materiales_veltes` | `0` | [70_postgame_veltes.rpy:11](../../game/70_postgame_veltes.rpy#L11) |

## Claves literales de flags usadas por el código

No todas están inicializadas en 00_core; algunas se crean al avanzar. Las formas pid + sufijo, formatos y actualizaciones de diccionario no quedan completas en este listado.

| Clave | Referencias | Primera referencia |
|---|---|---|
| `acceso_monasterio` | 4 | [03_tiempo.rpy:103](../../game/03_tiempo.rpy#L103) |
| `aldric_cumpleanos` | 2 | [21_aldenbrock_dialogos.rpy:352](../../game/21_aldenbrock_dialogos.rpy#L352) |
| `aldric_examen_aceptado` | 6 | [03_tiempo.rpy:132](../../game/03_tiempo.rpy#L132) |
| `aldric_examen_aprobado` | 5 | [21_aldenbrock_dialogos.rpy:361](../../game/21_aldenbrock_dialogos.rpy#L361) |
| `aldric_examen_dia` | 4 | [03_tiempo.rpy:132](../../game/03_tiempo.rpy#L132) |
| `aldric_examen_intentos` | 1 | [29_examen_aldric.rpy:44](../../game/29_examen_aldric.rpy#L44) |
| `aldric_examen_premiado` | 1 | [29_examen_aldric.rpy:51](../../game/29_examen_aldric.rpy#L51) |
| `aldric_examen_ultimo` | 1 | [29_examen_aldric.rpy:45](../../game/29_examen_aldric.rpy#L45) |
| `aldric_premio_objeto` | 3 | [29_examen_aldric.rpy:32](../../game/29_examen_aldric.rpy#L32) |
| `aldric_premio_pendiente` | 5 | [21_aldenbrock_dialogos.rpy:373](../../game/21_aldenbrock_dialogos.rpy#L373) |
| `alindras_hablada` | 2 | [54_arcos_elyra.rpy:36](../../game/54_arcos_elyra.rpy#L36) |
| `anillo_aceptado` | 4 | [36_ciudadela_vidas_y_misiones.rpy:232](../../game/36_ciudadela_vidas_y_misiones.rpy#L232) |
| `anillo_clientes` | 4 | [36_ciudadela_vidas_y_misiones.rpy:119](../../game/36_ciudadela_vidas_y_misiones.rpy#L119) |
| `anillo_devuelto` | 3 | [36_ciudadela_vidas_y_misiones.rpy:126](../../game/36_ciudadela_vidas_y_misiones.rpy#L126) |
| `anillo_encontrado` | 6 | [36_ciudadela_vidas_y_misiones.rpy:126](../../game/36_ciudadela_vidas_y_misiones.rpy#L126) |
| `arco_%s_completado` | 2 | [15_tecnicas_combinadas.rpy:27](../../game/15_tecnicas_combinadas.rpy#L27) |
| `arco_bram_completado` | 1 | [56_arcos_bram.rpy:77](../../game/56_arcos_bram.rpy#L77) |
| `arco_dorian_completado` | 2 | [19_progresion.rpy:109](../../game/19_progresion.rpy#L109) |
| `arco_elyra_completado` | 3 | [19_progresion.rpy:103](../../game/19_progresion.rpy#L103) |
| `arco_mira_completado` | 1 | [50_arcos_mira.rpy:48](../../game/50_arcos_mira.rpy#L48) |
| `arco_mira_iniciado` | 1 | [31_ciudadela_dialogos.rpy:194](../../game/31_ciudadela_dialogos.rpy#L194) |
| `arco_sable_completado` | 2 | [19_progresion.rpy:107](../../game/19_progresion.rpy#L107) |
| `arco_theron_completado` | 2 | [53_arcos_theron.rpy:48](../../game/53_arcos_theron.rpy#L48) |
| `arco_wren_completado` | 2 | [19_progresion.rpy:99](../../game/19_progresion.rpy#L99) |
| `arma_inicial` | 5 | [04_nodos_base.rpy:411](../../game/04_nodos_base.rpy#L411) |
| `arma_recibida` | 1 | [21_aldenbrock_dialogos.rpy:484](../../game/21_aldenbrock_dialogos.rpy#L484) |
| `asalto_ciudadela_iniciado` | 5 | [04_nodos_base.rpy:251](../../game/04_nodos_base.rpy#L251) |
| `asalto_ciudadela_pendiente` | 1 | [31_ciudadela_dialogos.rpy:986](../../game/31_ciudadela_dialogos.rpy#L986) |
| `asalto_resultados` | 2 | [46_asalto_ciudadela.rpy:166](../../game/46_asalto_ciudadela.rpy#L166) |
| `ataque_aldea` | 5 | [03_tiempo.rpy:88](../../game/03_tiempo.rpy#L88) |
| `ayuda_tierra` | 9 | [21_aldenbrock_dialogos.rpy:110](../../game/21_aldenbrock_dialogos.rpy#L110) |
| `bahia_wyndmere_visitada` | 1 | [42_transiciones_capitulos.rpy:27](../../game/42_transiciones_capitulos.rpy#L27) |
| `barco_ballenar` | 1 | [40_puerto_ballenar.rpy:163](../../game/40_puerto_ballenar.rpy#L163) |
| `bardo_marido_derrotado` | 2 | [38_bardo_memoria.rpy:77](../../game/38_bardo_memoria.rpy#L77) |
| `bastian_inocencia_contada` | 2 | [37_coliseo_fugitivo.rpy:104](../../game/37_coliseo_fugitivo.rpy#L104) |
| `bestiario_lore_final` | 1 | [13_bestiario.rpy:358](../../game/13_bestiario.rpy#L358) |
| `bestiario_notas_theron` | 2 | [10_party.rpy:11](../../game/10_party.rpy#L11) |
| `bram_cumpleanos_hablado` | 2 | [21_aldenbrock_dialogos.rpy:8](../../game/21_aldenbrock_dialogos.rpy#L8) |
| `bram_etapa1` | 2 | [21_aldenbrock_dialogos.rpy:17](../../game/21_aldenbrock_dialogos.rpy#L17) |
| `bram_flor_diara` | 1 | [56_arcos_bram.rpy:11](../../game/56_arcos_bram.rpy#L11) |
| `bram_herrero_real` | 4 | [56_arcos_bram.rpy:69](../../game/56_arcos_bram.rpy#L69) |
| `bram_muerto` | 3 | [42_transiciones_capitulos.rpy:88](../../game/42_transiciones_capitulos.rpy#L88) |
| `bram_sotano_completado` | 1 | [56_arcos_bram.rpy:25](../../game/56_arcos_bram.rpy#L25) |
| `bram_trabajo_thrain` | 3 | [03_tiempo.rpy:113](../../game/03_tiempo.rpy#L113) |
| `bunker_veltes_abierto` | 2 | [70_postgame_veltes.rpy:39](../../game/70_postgame_veltes.rpy#L39) |
| `buscar_dorian` | 9 | [10_party.rpy:88](../../game/10_party.rpy#L88) |
| `caleta_rovena_visitada` | 1 | [42_transiciones_capitulos.rpy:15](../../game/42_transiciones_capitulos.rpy#L15) |
| `cartas_consultas` | 3 | [36_ciudadela_vidas_y_misiones.rpy:374](../../game/36_ciudadela_vidas_y_misiones.rpy#L374) |
| `cartas_refugio_aceptadas` | 3 | [36_ciudadela_vidas_y_misiones.rpy:349](../../game/36_ciudadela_vidas_y_misiones.rpy#L349) |
| `cartas_refugio_completadas` | 5 | [36_ciudadela_vidas_y_misiones.rpy:359](../../game/36_ciudadela_vidas_y_misiones.rpy#L359) |
| `cedric_rey` | 1 | [42_transiciones_capitulos.rpy:97](../../game/42_transiciones_capitulos.rpy#L97) |
| `cena_bram` | 5 | [59_mapa_cierres.rpy:109](../../game/59_mapa_cierres.rpy#L109) |
| `cena_familia_dorian` | 3 | [58_revision_aldea.rpy:9](../../game/58_revision_aldea.rpy#L9) |
| `cena_familia_mira` | 4 | [35_ajustes_sin_arte.rpy:161](../../game/35_ajustes_sin_arte.rpy#L161) |
| `ciudadela_salida_lista` | 5 | [04_nodos_base.rpy:260](../../game/04_nodos_base.rpy#L260) |
| `companeros_capturados` | 1 | [60_secta_morwena.rpy:77](../../game/60_secta_morwena.rpy#L77) |
| `cuervos_preambulo_superado` | 1 | [59_cuervos_karmilla.rpy:76](../../game/59_cuervos_karmilla.rpy#L76) |
| `cueva_dorian_abierta` | 8 | [10_party.rpy:137](../../game/10_party.rpy#L137) |
| `cueva_rastros_aldenbrock` | 1 | [57_eventos_secundarios_v2.rpy:122](../../game/57_eventos_secundarios_v2.rpy#L122) |
| `demo_destigio_resuelto` | 5 | [04_nodos_base.rpy:251](../../game/04_nodos_base.rpy#L251) |
| `destigio_hablo` | 1 | [61_ysolda_destigio.rpy:31](../../game/61_ysolda_destigio.rpy#L31) |
| `destigio_interes_ysolda` | 2 | [47_asalto_escenas.rpy:213](../../game/47_asalto_escenas.rpy#L213) |
| `destigio_muerto` | 6 | [26_templos_elementales.rpy:67](../../game/26_templos_elementales.rpy#L67) |
| `dia_secuestro_ysolda` | 2 | [61_ysolda_destigio.rpy:13](../../game/61_ysolda_destigio.rpy#L13) |
| `dolor_derrotado` | 2 | [74_postgame_final.rpy:17](../../game/74_postgame_final.rpy#L17) |
| `don_nivel5_ofrecido` | 3 | [04_nodos_base.rpy:298](../../game/04_nodos_base.rpy#L298) |
| `dorian_con_sable_epilogo` | 1 | [71_epilogos.rpy:11](../../game/71_epilogos.rpy#L11) |
| `dorian_cree_mato_hector` | 1 | [41_regreso_aldenbrock.rpy:58](../../game/41_regreso_aldenbrock.rpy#L58) |
| `dorian_entrenado_sable` | 1 | [51_arcos_dorian.rpy:37](../../game/51_arcos_dorian.rpy#L37) |
| `dorian_etapa1` | 2 | [21_aldenbrock_dialogos.rpy:154](../../game/21_aldenbrock_dialogos.rpy#L154) |
| `dorian_hacha_misterio_hablado` | 2 | [31_ciudadela_dialogos.rpy:287](../../game/31_ciudadela_dialogos.rpy#L287) |
| `dorian_liderazgo_kael` | 2 | [31_ciudadela_dialogos.rpy:335](../../game/31_ciudadela_dialogos.rpy#L335) |
| `dorian_perdido` | 7 | [03_tiempo.rpy:90](../../game/03_tiempo.rpy#L90) |
| `dorian_plaza_espera` | 2 | [31_ciudadela_dialogos.rpy:324](../../game/31_ciudadela_dialogos.rpy#L324) |
| `dorian_reclutado` | 2 | [21_aldenbrock_dialogos.rpy:162](../../game/21_aldenbrock_dialogos.rpy#L162) |
| `dorian_reclutamiento_disponible` | 5 | [12_encargos_equipo.rpy:44](../../game/12_encargos_equipo.rpy#L44) |
| `dorian_recuerdo_corven` | 2 | [21_aldenbrock_dialogos.rpy:182](../../game/21_aldenbrock_dialogos.rpy#L182) |
| `dorian_recuperado` | 16 | [03_tiempo.rpy:90](../../game/03_tiempo.rpy#L90) |
| `dorian_silencio_ciudadela` | 2 | [31_ciudadela_dialogos.rpy:309](../../game/31_ciudadela_dialogos.rpy#L309) |
| `dragon_ceniza_encargo` | 4 | [04_nodos_base.rpy:269](../../game/04_nodos_base.rpy#L269) |
| `dragon_ceniza_escapo` | 5 | [04_nodos_base.rpy:269](../../game/04_nodos_base.rpy#L269) |
| `dragon_subsuelo_derrotado` | 1 | [60_bosque_costa_mina.rpy:104](../../game/60_bosque_costa_mina.rpy#L104) |
| `elric_cartas` | 2 | [21_aldenbrock_dialogos.rpy:574](../../game/21_aldenbrock_dialogos.rpy#L574) |
| `elric_flores` | 2 | [21_aldenbrock_dialogos.rpy:581](../../game/21_aldenbrock_dialogos.rpy#L581) |
| `elyra_carta_hernes` | 4 | [35_ajustes_sin_arte.rpy:213](../../game/35_ajustes_sin_arte.rpy#L213) |
| `elyra_casa_visitada` | 1 | [54_arcos_elyra.rpy:21](../../game/54_arcos_elyra.rpy#L21) |
| `elyra_hija_epilogo` | 1 | [54_arcos_elyra.rpy:83](../../game/54_arcos_elyra.rpy#L83) |
| `elyra_lectura_ambiente` | 2 | [31_ciudadela_dialogos.rpy:647](../../game/31_ciudadela_dialogos.rpy#L647) |
| `elyra_presentada` | 2 | [31_ciudadela_dialogos.rpy:634](../../game/31_ciudadela_dialogos.rpy#L634) |
| `elyra_reclutada` | 2 | [31_ciudadela_dialogos.rpy:622](../../game/31_ciudadela_dialogos.rpy#L622) |
| `encargos_mira_aceptados` | 6 | [11_mochila.rpy:226](../../game/11_mochila.rpy#L226) |
| `encargos_mira_completados` | 5 | [12_encargos_equipo.rpy:47](../../game/12_encargos_equipo.rpy#L47) |
| `escape_continente` | 1 | [61_ysolda_destigio.rpy:66](../../game/61_ysolda_destigio.rpy#L66) |
| `espada_para_soldado` | 5 | [12_encargos_equipo.rpy:34](../../game/12_encargos_equipo.rpy#L34) |
| `espada_soldado_entregada` | 5 | [12_encargos_equipo.rpy:34](../../game/12_encargos_equipo.rpy#L34) |
| `espiritu_%s_recompensa` | 1 | [26_templos_elementales.rpy:29](../../game/26_templos_elementales.rpy#L29) |
| `expedicion_puerto_ballenar` | 3 | [31_ciudadela_dialogos.rpy:978](../../game/31_ciudadela_dialogos.rpy#L978) |
| `extenia_visitada` | 1 | [42_transiciones_capitulos.rpy:74](../../game/42_transiciones_capitulos.rpy#L74) |
| `forastero_partio` | 4 | [03_tiempo.rpy:86](../../game/03_tiempo.rpy#L86) |
| `forastero_prueba_iniciada` | 1 | [58_revision_aldea.rpy:152](../../game/58_revision_aldea.rpy#L152) |
| `forja_silencio_visita` | 2 | [59_mapa_cierres.rpy:147](../../game/59_mapa_cierres.rpy#L147) |
| `fugitivo_ruta_abierta` | 4 | [37_coliseo_fugitivo.rpy:63](../../game/37_coliseo_fugitivo.rpy#L63) |
| `goblins_roban_objetos` | 4 | [12_encargos_equipo.rpy:49](../../game/12_encargos_equipo.rpy#L49) |
| `gorrak_derrotado` | 2 | [32_ciudadela_reclutas.rpy:68](../../game/32_ciudadela_reclutas.rpy#L68) |
| `gorrak_hacha_entregada` | 2 | [32_ciudadela_reclutas.rpy:70](../../game/32_ciudadela_reclutas.rpy#L70) |
| `gorrak_show_kael` | 2 | [32_ciudadela_reclutas.rpy:57](../../game/32_ciudadela_reclutas.rpy#L57) |
| `gorrak_victorias` | 3 | [32_ciudadela_reclutas.rpy:67](../../game/32_ciudadela_reclutas.rpy#L67) |
| `granjero_trabajo_dia` | 2 | [21_aldenbrock_dialogos.rpy:618](../../game/21_aldenbrock_dialogos.rpy#L618) |
| `gremio_ciclope` | 1 | [33_gremio_minijefes.rpy:30](../../game/33_gremio_minijefes.rpy#L30) |
| `gremio_manticora` | 1 | [33_gremio_minijefes.rpy:21](../../game/33_gremio_minijefes.rpy#L21) |
| `gremio_sirena` | 1 | [33_gremio_minijefes.rpy:39](../../game/33_gremio_minijefes.rpy#L39) |
| `greta_rumor_dia` | 2 | [36_ciudadela_vidas_y_misiones.rpy:434](../../game/36_ciudadela_vidas_y_misiones.rpy#L434) |
| `guardia_superado` | 3 | [04_nodos_base.rpy:409](../../game/04_nodos_base.rpy#L409) |
| `hablo_mira_descanso_cueva` | 1 | [59_cuervos_karmilla.rpy:52](../../game/59_cuervos_karmilla.rpy#L52) |
| `hacha_hector_reconocida` | 2 | [10_party.rpy:127](../../game/10_party.rpy#L127) |
| `hacha_hector_recuperada` | 6 | [10_party.rpy:127](../../game/10_party.rpy#L127) |
| `hector_busqueda_aceptada` | 4 | [21_aldenbrock_dialogos.rpy:150](../../game/21_aldenbrock_dialogos.rpy#L150) |
| `hector_busqueda_rastro` | 2 | [58_revision_aldea.rpy:13](../../game/58_revision_aldea.rpy#L13) |
| `hector_vivo` | 1 | [51_arcos_dorian.rpy:53](../../game/51_arcos_dorian.rpy#L53) |
| `irene_bienvenida` | 3 | [31_ciudadela_dialogos.rpy:781](../../game/31_ciudadela_dialogos.rpy#L781) |
| `irene_wren_explicada` | 2 | [32_irene_gremio.rpy:120](../../game/32_irene_gremio.rpy#L120) |
| `kael_herido_tras_asalto` | 1 | [46_asalto_ciudadela.rpy:369](../../game/46_asalto_ciudadela.rpy#L369) |
| `karmilla_confianza_inicial` | 1 | [57_eventos_secundarios_v2.rpy:79](../../game/57_eventos_secundarios_v2.rpy#L79) |
| `karmilla_muerta` | 2 | [41_regreso_aldenbrock.rpy:71](../../game/41_regreso_aldenbrock.rpy#L71) |
| `karmilla_primer_encuentro` | 3 | [57_eventos_secundarios_v2.rpy:47](../../game/57_eventos_secundarios_v2.rpy#L47) |
| `karmilla_recompensa_cueva` | 2 | [57_eventos_secundarios_v2.rpy:145](../../game/57_eventos_secundarios_v2.rpy#L145) |
| `lia_historia_trueque` | 2 | [36_ciudadela_vidas_y_misiones.rpy:173](../../game/36_ciudadela_vidas_y_misiones.rpy#L173) |
| `llegada_ciudadela` | 15 | [03_tiempo.rpy:90](../../game/03_tiempo.rpy#L90) |
| `llegada_lumensia` | 1 | [31_ciudadela_dialogos.rpy:629](../../game/31_ciudadela_dialogos.rpy#L629) |
| `lobo_lider_huerto_derrotado` | 2 | [21_aldenbrock_dialogos.rpy:827](../../game/21_aldenbrock_dialogos.rpy#L827) |
| `lobos_recompensa_pagada` | 3 | [21_aldenbrock_dialogos.rpy:600](../../game/21_aldenbrock_dialogos.rpy#L600) |
| `lothar_muerto` | 1 | [42_transiciones_capitulos.rpy:96](../../game/42_transiciones_capitulos.rpy#L96) |
| `lumenia_visitada` | 2 | [42_transiciones_capitulos.rpy:37](../../game/42_transiciones_capitulos.rpy#L37) |
| `lyanwe_explica_slevferia` | 2 | [31_ciudadela_dialogos.rpy:525](../../game/31_ciudadela_dialogos.rpy#L525) |
| `lyanwe_habla_slevferia` | 2 | [31_ciudadela_dialogos.rpy:523](../../game/31_ciudadela_dialogos.rpy#L523) |
| `marek_mortal` | 1 | [55_arcos_sable.rpy:46](../../game/55_arcos_sable.rpy#L46) |
| `marek_vivo` | 5 | [40_puerto_ballenar.rpy:192](../../game/40_puerto_ballenar.rpy#L192) |
| `milo_historia_escuchada` | 3 | [59_orfanato_historias.rpy:41](../../game/59_orfanato_historias.rpy#L41) |
| `milo_presentado` | 2 | [59_orfanato_historias.rpy:34](../../game/59_orfanato_historias.rpy#L34) |
| `milo_tratamiento_dia` | 2 | [59_orfanato_historias.rpy:29](../../game/59_orfanato_historias.rpy#L29) |
| `minero_alivio_comentado` | 2 | [60_bosque_costa_mina.rpy:105](../../game/60_bosque_costa_mina.rpy#L105) |
| `mira_charla_casa_elegida` | 3 | [31_ciudadela_dialogos.rpy:245](../../game/31_ciudadela_dialogos.rpy#L245) |
| `mira_elyra_acuerdo` | 1 | [50_arcos_mira.rpy:81](../../game/50_arcos_mira.rpy#L81) |
| `mira_en_party` | 1 | [10_party.rpy:14](../../game/10_party.rpy#L14) |
| `mira_etapa1` | 2 | [21_aldenbrock_dialogos.rpy:93](../../game/21_aldenbrock_dialogos.rpy#L93) |
| `mira_madre_congelada` | 2 | [41_regreso_aldenbrock.rpy:37](../../game/41_regreso_aldenbrock.rpy#L37) |
| `mira_madre_curada` | 3 | [19_progresion.rpy:101](../../game/19_progresion.rpy#L101) |
| `mira_reclutada` | 2 | [10_party.rpy:13](../../game/10_party.rpy#L13) |
| `mira_reclutado` | 1 | [12_encargos_equipo.rpy:69](../../game/12_encargos_equipo.rpy#L69) |
| `mira_recuerdo_escuela` | 2 | [21_aldenbrock_dialogos.rpy:129](../../game/21_aldenbrock_dialogos.rpy#L129) |
| `mira_refugio_ayuda_precisa` | 1 | [31_ciudadela_dialogos.rpy:271](../../game/31_ciudadela_dialogos.rpy#L271) |
| `mira_refugio_charla_pasado` | 1 | [31_ciudadela_dialogos.rpy:259](../../game/31_ciudadela_dialogos.rpy#L259) |
| `mira_refugio_delicado_visto` | 2 | [31_ciudadela_dialogos.rpy:137](../../game/31_ciudadela_dialogos.rpy#L137) |
| `mira_refugio_disculpa` | 3 | [31_ciudadela_dialogos.rpy:142](../../game/31_ciudadela_dialogos.rpy#L142) |
| `mira_refugio_forzado_desastre` | 3 | [31_ciudadela_dialogos.rpy:142](../../game/31_ciudadela_dialogos.rpy#L142) |
| `mira_refugio_percepcion` | 2 | [31_ciudadela_dialogos.rpy:171](../../game/31_ciudadela_dialogos.rpy#L171) |
| `mira_refugio_se_fue` | 1 | [31_ciudadela_dialogos.rpy:283](../../game/31_ciudadela_dialogos.rpy#L283) |
| `mira_refugio_suministros` | 2 | [31_ciudadela_dialogos.rpy:161](../../game/31_ciudadela_dialogos.rpy#L161) |
| `mision_alraune` | 5 | [34_misiones_arcos_ciudadela.rpy:7](../../game/34_misiones_arcos_ciudadela.rpy#L7) |
| `mision_coliseo` | 4 | [31_ciudadela_dialogos.rpy:741](../../game/31_ciudadela_dialogos.rpy#L741) |
| `mision_hernes` | 2 | [35_ajustes_sin_arte.rpy:214](../../game/35_ajustes_sin_arte.rpy#L214) |
| `mision_occam` | 6 | [28_revision_jugabilidad.rpy:125](../../game/28_revision_jugabilidad.rpy#L125) |
| `mision_occam_documentos` | 5 | [34_misiones_arcos_ciudadela.rpy:25](../../game/34_misiones_arcos_ciudadela.rpy#L25) |
| `mision_theron_lyanwe` | 2 | [31_ciudadela_dialogos.rpy:576](../../game/31_ciudadela_dialogos.rpy#L576) |
| `morwena_companeros_capturados` | 2 | [60_secta_morwena.rpy:76](../../game/60_secta_morwena.rpy#L76) |
| `morwena_derrotada` | 2 | [42_transiciones_capitulos.rpy:68](../../game/42_transiciones_capitulos.rpy#L68) |
| `morwena_diario_1` | 1 | [60_secta_morwena.rpy:11](../../game/60_secta_morwena.rpy#L11) |
| `morwena_diario_2` | 1 | [60_secta_morwena.rpy:22](../../game/60_secta_morwena.rpy#L22) |
| `morwena_muerta` | 1 | [60_secta_morwena.rpy:94](../../game/60_secta_morwena.rpy#L94) |
| `nerea_presentada` | 2 | [36_ciudadela_vidas_y_misiones.rpy:336](../../game/36_ciudadela_vidas_y_misiones.rpy#L336) |
| `nico_reparacion` | 2 | [59_orfanato_historias.rpy:131](../../game/59_orfanato_historias.rpy#L131) |
| `nivel_5` | 2 | [20_tutorial.rpy:40](../../game/20_tutorial.rpy#L40) |
| `objeto_granjero_devuelto` | 2 | [21_aldenbrock_dialogos.rpy:606](../../game/21_aldenbrock_dialogos.rpy#L606) |
| `objeto_miranda_devuelto` | 2 | [21_aldenbrock_dialogos.rpy:290](../../game/21_aldenbrock_dialogos.rpy#L290) |
| `objeto_ysolda_devuelto` | 2 | [21_aldenbrock_dialogos.rpy:417](../../game/21_aldenbrock_dialogos.rpy#L417) |
| `orfanato_abierto` | 7 | [36_ciudadela_vidas_y_misiones.rpy:65](../../game/36_ciudadela_vidas_y_misiones.rpy#L65) |
| `pausa_cueva_mira` | 1 | [59_cuervos_karmilla.rpy:35](../../game/59_cuervos_karmilla.rpy#L35) |
| `perrin_historia_trueque` | 2 | [36_ciudadela_vidas_y_misiones.rpy:160](../../game/36_ciudadela_vidas_y_misiones.rpy#L160) |
| `perrin_intercambios` | 1 | [21_aldenbrock_dialogos.rpy:926](../../game/21_aldenbrock_dialogos.rpy#L926) |
| `postgame_completado` | 2 | [70_postgame_veltes.rpy:103](../../game/70_postgame_veltes.rpy#L103) |
| `prueba_` | 1 | [29_progreso_rutas_don.rpy:12](../../game/29_progreso_rutas_don.rpy#L12) |
| `prueba_don_completada` | 4 | [19_progresion.rpy:111](../../game/19_progresion.rpy#L111) |
| `prueba_luz_paso` | 5 | [29_nodos_historia.rpy:111](../../game/29_nodos_historia.rpy#L111) |
| `prueba_sombra_paso` | 5 | [29_nodos_historia.rpy:157](../../game/29_nodos_historia.rpy#L157) |
| `prueba_tierra_aceptada` | 6 | [04_nodos_base.rpy:326](../../game/04_nodos_base.rpy#L326) |
| `prueba_tierra_superada` | 8 | [04_nodos_base.rpy:326](../../game/04_nodos_base.rpy#L326) |
| `quimera_laboratorio_derrotada` | 2 | [74_postgame_final.rpy:15](../../game/74_postgame_final.rpy#L15) |
| `ralf_vivo` | 3 | [19_progresion.rpy:99](../../game/19_progresion.rpy#L99) |
| `reencuentro_refugiados` | 1 | [31_ciudadela_dialogos.rpy:779](../../game/31_ciudadela_dialogos.rpy#L779) |
| `regreso_aldenbrock` | 2 | [21_aldenbrock_dialogos.rpy:801](../../game/21_aldenbrock_dialogos.rpy#L801) |
| `ren_sin_peluca` | 1 | [37_coliseo_fugitivo.rpy:171](../../game/37_coliseo_fugitivo.rpy#L171) |
| `reunion_final` | 1 | [72_reunion_final.rpy:23](../../game/72_reunion_final.rpy#L23) |
| `ruta_ysolda` | 5 | [62_finales.rpy:11](../../game/62_finales.rpy#L11) |
| `sable_berserker` | 1 | [40_puerto_ballenar.rpy:193](../../game/40_puerto_ballenar.rpy#L193) |
| `sable_copa_sin_agenda` | 2 | [31_ciudadela_dialogos.rpy:667](../../game/31_ciudadela_dialogos.rpy#L667) |
| `sable_copas` | 6 | [31_ciudadela_dialogos.rpy:686](../../game/31_ciudadela_dialogos.rpy#L686) |
| `sable_gorrak_show` | 2 | [31_ciudadela_dialogos.rpy:677](../../game/31_ciudadela_dialogos.rpy#L677) |
| `sable_habla_gorrak` | 2 | [31_ciudadela_dialogos.rpy:730](../../game/31_ciudadela_dialogos.rpy#L730) |
| `sable_reclutada` | 6 | [31_ciudadela_dialogos.rpy:664](../../game/31_ciudadela_dialogos.rpy#L664) |
| `sable_voluntad_mirada` | 2 | [31_ciudadela_dialogos.rpy:719](../../game/31_ciudadela_dialogos.rpy#L719) |
| `sacerdote_clase_refugiados` | 2 | [31_ciudadela_dialogos.rpy:101](../../game/31_ciudadela_dialogos.rpy#L101) |
| `sacerdote_respeto_ysolda` | 2 | [31_ciudadela_dialogos.rpy:111](../../game/31_ciudadela_dialogos.rpy#L111) |
| `sanadores_liberados` | 1 | [60_secta_morwena.rpy:97](../../game/60_secta_morwena.rpy#L97) |
| `secta_ballenar` | 2 | [40_puerto_ballenar.rpy:219](../../game/40_puerto_ballenar.rpy#L219) |
| `secta_conocida` | 5 | [31_ciudadela_dialogos.rpy:452](../../game/31_ciudadela_dialogos.rpy#L452) |
| `secta_sigue_grupo` | 1 | [60_secta_morwena.rpy:31](../../game/60_secta_morwena.rpy#L31) |
| `slevferia_visitada` | 1 | [42_transiciones_capitulos.rpy:47](../../game/42_transiciones_capitulos.rpy#L47) |
| `sombra_desaprobaciones` | 1 | [58_revision_aldea.rpy:120](../../game/58_revision_aldea.rpy#L120) |
| `sombra_interior_derrotada` | 1 | [24_prueba_don_prota.rpy:30](../../game/24_prueba_don_prota.rpy#L30) |
| `sombra_libro_entregado` | 4 | [21_aldenbrock_dialogos.rpy:402](../../game/21_aldenbrock_dialogos.rpy#L402) |
| `sombra_libro_robado` | 5 | [21_aldenbrock_dialogos.rpy:402](../../game/21_aldenbrock_dialogos.rpy#L402) |
| `sombra_prueba_aceptada` | 3 | [21_aldenbrock_dialogos.rpy:768](../../game/21_aldenbrock_dialogos.rpy#L768) |
| `sombra_prueba_superada` | 2 | [20_tutorial.rpy:182](../../game/20_tutorial.rpy#L182) |
| `sombra_respuestas` | 7 | [21_aldenbrock_dialogos.rpy:777](../../game/21_aldenbrock_dialogos.rpy#L777) |
| `sombra_robo_aceptado` | 3 | [21_aldenbrock_dialogos.rpy:402](../../game/21_aldenbrock_dialogos.rpy#L402) |
| `talk_bram_don` | 2 | [21_aldenbrock_dialogos.rpy:67](../../game/21_aldenbrock_dialogos.rpy#L67) |
| `talk_bram_madre` | 2 | [21_aldenbrock_dialogos.rpy:54](../../game/21_aldenbrock_dialogos.rpy#L54) |
| `talk_dorian_don` | 2 | [21_aldenbrock_dialogos.rpy:176](../../game/21_aldenbrock_dialogos.rpy#L176) |
| `talk_dorian_estado` | 2 | [21_aldenbrock_dialogos.rpy:171](../../game/21_aldenbrock_dialogos.rpy#L171) |
| `talk_forastero_quien` | 2 | [21_aldenbrock_dialogos.rpy:763](../../game/21_aldenbrock_dialogos.rpy#L763) |
| `talk_granjero_lobos` | 2 | [21_aldenbrock_dialogos.rpy:627](../../game/21_aldenbrock_dialogos.rpy#L627) |
| `talk_greta_chisme` | 3 | [21_aldenbrock_dialogos.rpy:542](../../game/21_aldenbrock_dialogos.rpy#L542) |
| `talk_greta_huerto` | 2 | [21_aldenbrock_dialogos.rpy:550](../../game/21_aldenbrock_dialogos.rpy#L550) |
| `talk_greta_que` | 2 | [21_aldenbrock_dialogos.rpy:555](../../game/21_aldenbrock_dialogos.rpy#L555) |
| `talk_hector_estado` | 2 | [21_aldenbrock_dialogos.rpy:662](../../game/21_aldenbrock_dialogos.rpy#L662) |
| `talk_hector_lobos` | 2 | [21_aldenbrock_dialogos.rpy:670](../../game/21_aldenbrock_dialogos.rpy#L670) |
| `talk_mira_ayuda` | 2 | [21_aldenbrock_dialogos.rpy:122](../../game/21_aldenbrock_dialogos.rpy#L122) |
| `talk_mira_trabajo` | 2 | [21_aldenbrock_dialogos.rpy:116](../../game/21_aldenbrock_dialogos.rpy#L116) |
| `talk_miranda_botica` | 2 | [21_aldenbrock_dialogos.rpy:301](../../game/21_aldenbrock_dialogos.rpy#L301) |
| `talk_miranda_nombre` | 2 | [21_aldenbrock_dialogos.rpy:307](../../game/21_aldenbrock_dialogos.rpy#L307) |
| `talk_nadia_familia` | 2 | [21_aldenbrock_dialogos.rpy:745](../../game/21_aldenbrock_dialogos.rpy#L745) |
| `talk_soldado_don` | 2 | [21_aldenbrock_dialogos.rpy:511](../../game/21_aldenbrock_dialogos.rpy#L511) |
| `talk_tomas_hacer` | 2 | [21_aldenbrock_dialogos.rpy:695](../../game/21_aldenbrock_dialogos.rpy#L695) |
| `talk_tomas_secreto` | 2 | [21_aldenbrock_dialogos.rpy:705](../../game/21_aldenbrock_dialogos.rpy#L705) |
| `theron_codice_obtenido` | 5 | [34_misiones_arcos_ciudadela.rpy:25](../../game/34_misiones_arcos_ciudadela.rpy#L25) |
| `theron_desbloqueado` | 6 | [31_ciudadela_dialogos.rpy:545](../../game/31_ciudadela_dialogos.rpy#L545) |
| `theron_discusion_metodo` | 2 | [31_ciudadela_dialogos.rpy:557](../../game/31_ciudadela_dialogos.rpy#L557) |
| `theron_final_occam` | 3 | [53_arcos_theron.rpy:87](../../game/53_arcos_theron.rpy#L87) |
| `theron_grupo_costumbre` | 2 | [31_ciudadela_dialogos.rpy:568](../../game/31_ciudadela_dialogos.rpy#L568) |
| `theron_prueba_autoria` | 2 | [31_ciudadela_dialogos.rpy:596](../../game/31_ciudadela_dialogos.rpy#L596) |
| `theron_quazelia` | 2 | [19_progresion.rpy:105](../../game/19_progresion.rpy#L105) |
| `theron_reclutado` | 4 | [31_ciudadela_dialogos.rpy:530](../../game/31_ciudadela_dialogos.rpy#L530) |
| `thrain_compite_herrero_real` | 2 | [56_arcos_bram.rpy:70](../../game/56_arcos_bram.rpy#L70) |
| `thrain_reconoce_bram` | 3 | [31_ciudadela_dialogos.rpy:351](../../game/31_ciudadela_dialogos.rpy#L351) |
| `tiburon_arena_derrotado` | 2 | [40_puerto_ballenar.rpy:209](../../game/40_puerto_ballenar.rpy#L209) |
| `tomas_examen_hecho` | 5 | [03_tiempo.rpy:132](../../game/03_tiempo.rpy#L132) |
| `tomas_resultado_hablado` | 1 | [21_aldenbrock_dialogos.rpy:689](../../game/21_aldenbrock_dialogos.rpy#L689) |
| `tragos_cantidad` | 4 | [35_ajustes_sin_arte.rpy:19](../../game/35_ajustes_sin_arte.rpy#L19) |
| `tragos_tanda` | 3 | [35_ajustes_sin_arte.rpy:19](../../game/35_ajustes_sin_arte.rpy#L19) |
| `tres_oleadas_cuervos_superadas` | 1 | [59_cuervos_karmilla.rpy:100](../../game/59_cuervos_karmilla.rpy#L100) |
| `tristeza_derrotada` | 2 | [74_postgame_final.rpy:17](../../game/74_postgame_final.rpy#L17) |
| `troll_dorian_derrotado` | 3 | [10_party.rpy:115](../../game/10_party.rpy#L115) |
| `true_dispel_mira` | 2 | [42_transiciones_capitulos.rpy:56](../../game/42_transiciones_capitulos.rpy#L56) |
| `true_dispel_wren` | 1 | [42_transiciones_capitulos.rpy:55](../../game/42_transiciones_capitulos.rpy#L55) |
| `trueques_realizados` | 1 | [36_ciudadela_vidas_y_misiones.rpy:105](../../game/36_ciudadela_vidas_y_misiones.rpy#L105) |
| `tutorial_completo` | 1 | [20_tutorial.rpy:39](../../game/20_tutorial.rpy#L39) |
| `tutorial_don_obtenido` | 8 | [03_tiempo.rpy:86](../../game/03_tiempo.rpy#L86) |
| `veltes_apagado` | 1 | [70_postgame_veltes.rpy:80](../../game/70_postgame_veltes.rpy#L80) |
| `viuda_despedida` | 8 | [36_ciudadela_vidas_y_misiones.rpy:63](../../game/36_ciudadela_vidas_y_misiones.rpy#L63) |
| `viuda_flores_aceptadas` | 6 | [36_ciudadela_vidas_y_misiones.rpy:287](../../game/36_ciudadela_vidas_y_misiones.rpy#L287) |
| `viuda_flores_recogidas` | 7 | [36_ciudadela_vidas_y_misiones.rpy:135](../../game/36_ciudadela_vidas_y_misiones.rpy#L135) |
| `wren_ayuda_registro` | 2 | [34_misiones_arcos_ciudadela.rpy:86](../../game/34_misiones_arcos_ciudadela.rpy#L86) |
| `wren_combates_restantes` | 10 | [11_mochila.rpy:347](../../game/11_mochila.rpy#L347) |
| `wren_contrataciones` | 5 | [32_irene_gremio.rpy:121](../../game/32_irene_gremio.rpy#L121) |
| `wren_dos_alraunes` | 5 | [34_misiones_arcos_ciudadela.rpy:23](../../game/34_misiones_arcos_ciudadela.rpy#L23) |
| `wren_especies` | 4 | [34_misiones_arcos_ciudadela.rpy:23](../../game/34_misiones_arcos_ciudadela.rpy#L23) |
| `wren_habla_ralf` | 3 | [34_misiones_arcos_ciudadela.rpy:63](../../game/34_misiones_arcos_ciudadela.rpy#L63) |
| `wren_medicina_preparada` | 6 | [34_misiones_arcos_ciudadela.rpy:5](../../game/34_misiones_arcos_ciudadela.rpy#L5) |
| `wren_presentada` | 1 | [32_irene_gremio.rpy:133](../../game/32_irene_gremio.rpy#L133) |
| `wren_reclutada` | 11 | [09_combate.rpy:655](../../game/09_combate.rpy#L655) |
| `wren_union_dia` | 3 | [35_ajustes_sin_arte.rpy:60](../../game/35_ajustes_sin_arte.rpy#L60) |
| `ysolda_boche_sacerdote` | 5 | [31_ciudadela_dialogos.rpy:13](../../game/31_ciudadela_dialogos.rpy#L13) |
| `ysolda_capsula_vista` | 1 | [61_ysolda_destigio.rpy:22](../../game/61_ysolda_destigio.rpy#L22) |
| `ysolda_cinta_elric` | 2 | [21_aldenbrock_dialogos.rpy:429](../../game/21_aldenbrock_dialogos.rpy#L429) |
| `ysolda_falsa_alarma_comentada` | 1 | [58_revision_aldea.rpy:147](../../game/58_revision_aldea.rpy#L147) |
| `ysolda_falsa_alarma_pendiente` | 3 | [58_revision_aldea.rpy:136](../../game/58_revision_aldea.rpy#L136) |
| `ysolda_libros_aceptados` | 5 | [36_ciudadela_vidas_y_misiones.rpy:328](../../game/36_ciudadela_vidas_y_misiones.rpy#L328) |
| `ysolda_libros_en_mochila` | 4 | [36_ciudadela_vidas_y_misiones.rpy:325](../../game/36_ciudadela_vidas_y_misiones.rpy#L325) |
| `ysolda_libros_recuperados` | 6 | [31_ciudadela_dialogos.rpy:39](../../game/31_ciudadela_dialogos.rpy#L39) |
| `ysolda_lore_muerte` | 3 | [21_aldenbrock_dialogos.rpy:437](../../game/21_aldenbrock_dialogos.rpy#L437) |
| `ysolda_muerta` | 5 | [61_ysolda_destigio.rpy:38](../../game/61_ysolda_destigio.rpy#L38) |
| `ysolda_pociones_refugiados` | 4 | [31_ciudadela_dialogos.rpy:36](../../game/31_ciudadela_dialogos.rpy#L36) |
| `ysolda_poseida` | 2 | [61_ysolda_destigio.rpy:47](../../game/61_ysolda_destigio.rpy#L47) |
| `ysolda_recuerdo_elric` | 2 | [31_ciudadela_dialogos.rpy:45](../../game/31_ciudadela_dialogos.rpy#L45) |
| `ysolda_secuestrada` | 2 | [47_asalto_escenas.rpy:214](../../game/47_asalto_escenas.rpy#L214) |
| `ysolda_suministros_aceptados` | 2 | [39_gremio_rutas_personales.rpy:55](../../game/39_gremio_rutas_personales.rpy#L55) |
| `ysolda_viva` | 4 | [61_ysolda_destigio.rpy:37](../../game/61_ysolda_destigio.rpy#L37) |

## Funciones con varias definiciones

Hay reemplazos y envolturas; no asumir que la primera definición es la que gobierna el juego. Confirmar prioridades init antes de editar.

- `avanzar_bloque`: [03_tiempo.rpy:72](../../game/03_tiempo.rpy#L72), [59_mapa_cierres.rpy:65](../../game/59_mapa_cierres.rpy#L65).
- `npc_visible`: [03_tiempo.rpy:84](../../game/03_tiempo.rpy#L84), [37_coliseo_fugitivo.rpy:36](../../game/37_coliseo_fugitivo.rpy#L36), [38_bardo_memoria.rpy:27](../../game/38_bardo_memoria.rpy#L27), [59_mapa_cierres.rpy:108](../../game/59_mapa_cierres.rpy#L108).
- `nodo_de_npc`: [03_tiempo.rpy:98](../../game/03_tiempo.rpy#L98), [36_ciudadela_vidas_y_misiones.rpy:61](../../game/36_ciudadela_vidas_y_misiones.rpy#L61), [38_bardo_memoria.rpy:33](../../game/38_bardo_memoria.rpy#L33), [39_gremio_rutas_personales.rpy:26](../../game/39_gremio_rutas_personales.rpy#L26), [59_escolta_silvan.rpy:7](../../game/59_escolta_silvan.rpy#L7), [59_revision_playtest.rpy:84](../../game/59_revision_playtest.rpy#L84).
- `avanzar_hasta_manana`: [03_tiempo.rpy:150](../../game/03_tiempo.rpy#L150), [59_mapa_cierres.rpy:72](../../game/59_mapa_cierres.rpy#L72).
- `nodo_destino_disponible`: [04_nodos_base.rpy:44](../../game/04_nodos_base.rpy#L44), [38_bardo_memoria.rpy:54](../../game/38_bardo_memoria.rpy#L54), [39_gremio_rutas_personales.rpy:32](../../game/39_gremio_rutas_personales.rpy#L32), [59_ciudadela_norte.rpy:150](../../game/59_ciudadela_norte.rpy#L150), [59_mapa_cierres.rpy:15](../../game/59_mapa_cierres.rpy#L15), [60_bosque_costa_mina.rpy:89](../../game/60_bosque_costa_mina.rpy#L89).
- `npcs_visibles_nodo`: [04_nodos_base.rpy:58](../../game/04_nodos_base.rpy#L58), [38_bardo_memoria.rpy:43](../../game/38_bardo_memoria.rpy#L43).
- `__init__`: [09_combate.rpy:22](../../game/09_combate.rpy#L22), [09_combate.rpy:117](../../game/09_combate.rpy#L117).
- `preparar_batalla`: [09_combate.rpy:143](../../game/09_combate.rpy#L143), [46_asalto_ciudadela.rpy:222](../../game/46_asalto_ciudadela.rpy#L222).
- `consumir_turno`: [09_combate.rpy:204](../../game/09_combate.rpy#L204), [46_asalto_ciudadela.rpy:266](../../game/46_asalto_ciudadela.rpy#L266).
- `fin_batalla_check`: [09_combate.rpy:223](../../game/09_combate.rpy#L223), [46_asalto_ciudadela.rpy:236](../../game/46_asalto_ciudadela.rpy#L236).
- `agregar_companero`: [10_party.rpy:8](../../game/10_party.rpy#L8), [59_revision_playtest.rpy:19](../../game/59_revision_playtest.rpy#L19).
- `activar_companero`: [10_party.rpy:38](../../game/10_party.rpy#L38), [59_revision_playtest.rpy:11](../../game/59_revision_playtest.rpy#L11).
- `dano_magico`: [17_magia.rpy:35](../../game/17_magia.rpy#L35), [46_asalto_ciudadela.rpy:299](../../game/46_asalto_ciudadela.rpy#L299).
- `ejecutar_magia`: [17_magia.rpy:196](../../game/17_magia.rpy#L196), [46_asalto_ciudadela.rpy:306](../../game/46_asalto_ciudadela.rpy#L306).
- `crear_enemigo_db`: [18_enemigos_economia.rpy:87](../../game/18_enemigos_economia.rpy#L87), [59_ents_tierra.rpy:4](../../game/59_ents_tierra.rpy#L4).
- `generar_encuentro_zona`: [18_enemigos_economia.rpy:119](../../game/18_enemigos_economia.rpy#L119), [59_bosque_escalones.rpy:50](../../game/59_bosque_escalones.rpy#L50), [59_ciudadela_norte.rpy:207](../../game/59_ciudadela_norte.rpy#L207), [59_ents_tierra.rpy:13](../../game/59_ents_tierra.rpy#L13).
- `recompensa_enemigo`: [18_enemigos_economia.rpy:151](../../game/18_enemigos_economia.rpy#L151), [59_hacha_hector.rpy:16](../../game/59_hacha_hector.rpy#L16).
- `ejecutar_ia_enemigo`: [18_enemigos_economia.rpy:320](../../game/18_enemigos_economia.rpy#L320), [46_asalto_ciudadela.rpy:317](../../game/46_asalto_ciudadela.rpy#L317), [59_ents_tierra.rpy:21](../../game/59_ents_tierra.rpy#L21), [59_sable_coliseo.rpy:40](../../game/59_sable_coliseo.rpy#L40), [59_troll_dorian.rpy:16](../../game/59_troll_dorian.rpy#L16).
- `guardar_recursos_combate`: [23_recursos_manual.rpy:22](../../game/23_recursos_manual.rpy#L22), [46_asalto_ciudadela.rpy:338](../../game/46_asalto_ciudadela.rpy#L338).
- `enemigo_humano`: [28_revision_jugabilidad.rpy:9](../../game/28_revision_jugabilidad.rpy#L9), [35_ajustes_sin_arte.rpy:250](../../game/35_ajustes_sin_arte.rpy#L250).
- `imagen_combate`: [28_revision_jugabilidad.rpy:12](../../game/28_revision_jugabilidad.rpy#L12), [35_ajustes_sin_arte.rpy:108](../../game/35_ajustes_sin_arte.rpy#L108).
- `usar_item_batalla`: [28_revision_jugabilidad.rpy:32](../../game/28_revision_jugabilidad.rpy#L32), [35_ajustes_sin_arte.rpy:221](../../game/35_ajustes_sin_arte.rpy#L221).
- `encargo_gremio_disponible`: [32_irene_gremio.rpy:72](../../game/32_irene_gremio.rpy#L72), [59_ciudadela_norte.rpy:135](../../game/59_ciudadela_norte.rpy#L135).
- `acciones_arcos_nodo`: [34_misiones_arcos_ciudadela.rpy:20](../../game/34_misiones_arcos_ciudadela.rpy#L20), [36_ciudadela_vidas_y_misiones.rpy:144](../../game/36_ciudadela_vidas_y_misiones.rpy#L144), [37_coliseo_fugitivo.rpy:42](../../game/37_coliseo_fugitivo.rpy#L42), [39_gremio_rutas_personales.rpy:38](../../game/39_gremio_rutas_personales.rpy#L38), [58_revision_aldea.rpy:4](../../game/58_revision_aldea.rpy#L4), [59_mapa_cierres.rpy:114](../../game/59_mapa_cierres.rpy#L114), [59_orfanato_historias.rpy:21](../../game/59_orfanato_historias.rpy#L21).
- `restaurar_equipo_arco`: [34_misiones_arcos_ciudadela.rpy:47](../../game/34_misiones_arcos_ciudadela.rpy#L47), [35_ajustes_sin_arte.rpy:246](../../game/35_ajustes_sin_arte.rpy#L246).
- `cerrar_combate_wren`: [35_ajustes_sin_arte.rpy:62](../../game/35_ajustes_sin_arte.rpy#L62), [46_asalto_ciudadela.rpy:345](../../game/46_asalto_ciudadela.rpy#L345).
- `companeros_reclutados`: [35_ajustes_sin_arte.rpy:90](../../game/35_ajustes_sin_arte.rpy#L90), [59_revision_playtest.rpy:26](../../game/59_revision_playtest.rpy#L26).
- `recibir_botin_combate`: [35_ajustes_sin_arte.rpy:281](../../game/35_ajustes_sin_arte.rpy#L281), [59_hacha_hector.rpy:23](../../game/59_hacha_hector.rpy#L23).
- `es_nodo_ciudadela`: [39_gremio_rutas_personales.rpy:6](../../game/39_gremio_rutas_personales.rpy#L6), [59_ciudadela_norte.rpy:102](../../game/59_ciudadela_norte.rpy#L102).
- `sprite_pose_combate`: [43_arte_retornado.rpy:47](../../game/43_arte_retornado.rpy#L47), [59_sprites_armas.rpy:16](../../game/59_sprites_armas.rpy#L16).
- `region_mapa_ciudadela`: [59_ciudadela_norte.rpy:190](../../game/59_ciudadela_norte.rpy#L190), [60_bosque_costa_mina.rpy:83](../../game/60_bosque_costa_mina.rpy#L83).
