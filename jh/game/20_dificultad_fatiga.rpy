# renpy
# BRAVIESTALE — dificultad adaptativa suave + sueño/fatiga

init python:
    def registrar_derrota():
        store.muertes_recientes += 1
        store.victorias_recientes = 0
        # 3 derrotas: -5% daño y -5% AGI al enemigo.
        # 4+ derrotas: además +5% DEF para el jugador/grupo.
        if store.muertes_recientes >= 3:
            store.ajuste_dificultad = -1
        if store.muertes_recientes >= 4:
            store.ajuste_dificultad = -2

    def registrar_victoria():
        store.victorias_recientes += 1
        if store.victorias_recientes >= 4:
            store.muertes_recientes = 0
            store.victorias_recientes = 0
            store.ajuste_dificultad = 0

    def mult_dificultad_enemigo():
        # Balance normal: sin reducción Fácil ni suavizado adaptativo.
        return {"atk":1.0,"agi":1.0,"hp":1.0,"estado":1.0}

    def bonus_defensa_adaptativa():
        return 1.0

    def actualizar_fatiga():
        # La fatiga queda desactivada en la versión sin calendario jugable.
        # Conservamos las variables antiguas para que las partidas guardadas
        # y escenas heredadas sigan cargando sin errores.
        store.dias_sin_dormir = 0
        store.fatiga_nivel = 0
        return 0

    def mult_fatiga():
        actualizar_fatiga()
        return 1.0

    def dormir_pagando(hasta_manana=True):
        costo = 1
        if store.oro < costo:
            return False
        store.oro -= costo
        # Solo recupera al grupo; cada punto de descanso aplica su tanda con dormir_una_tanda().
        store.ultima_noche_dormida = store.dia
        store.dias_sin_dormir = 0
        store.fatiga_nivel = 0
        restaurar_grupo()
        return True
