# renpy
# BRAVIESTALE — checks, economía, PER/SUE y eventos por tanda
init python:
    EVENTOS_TANDA=[]

    def registrar_evento_tanda(evento_id,nodo=None,bloques=None,flag=None):
        EVENTOS_TANDA.append({"id":evento_id,"nodo":nodo,"bloques":bloques or ["mañana","tarde","noche"],"flag":flag})

    def evento_tanda_disponible(evento_id):
        for e in EVENTOS_TANDA:
            if e["id"]!=evento_id: continue
            if e["nodo"] and store.current_node!=e["nodo"]: return False
            if store.bloque not in e["bloques"]: return False
            if e["flag"] and not store.flags.get(e["flag"],False): return False
            return True
        return False

    def prob_encuentro(base=.50):
        reduccion=min(.20,max(0,store.percepcion-1)*.002)
        return max(.20,base-reduccion)

    def bonus_loot():
        return min(.35,max(0,store.suerte-1)*.0035)

    def recompensa_oro(base):
        mult=(1.0+bonus_loot())*renpy.random.uniform(.92,1.08)
        return max(1,int(round(base*mult)))

    def check_descubrimiento(stat,minimo,evento_id=None):
        ok=cumple_stat(stat,minimo)
        if ok and evento_id and evento_id not in store.eventos_stat_descubiertos:
            store.eventos_stat_descubiertos.append(evento_id)
        return ok
