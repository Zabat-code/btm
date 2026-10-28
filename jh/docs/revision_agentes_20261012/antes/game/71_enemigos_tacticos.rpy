# Arquetipos legibles. Las IA narrativas/norte/cueva/trío conservan su guion.
init 925 python:
    REP_PISTAS = {
        "tanque":"Cubrirá a sus aliados. Disipa su protección o usa ataques de área.",
        "guerrero":"Rompe guardias; alterna daño con presión. Ceguera y Debilidad reducen su peligro.",
        "berserker":"Anuncia un golpe pesado y queda vulnerable. Defiende o interrumpe antes de la descarga.",
        "ladron":"Busca al herido; humo y pasos evasivos. Usa un golpe certero o magia.",
        "arquero":"Apunta antes de disparar. Protege al marcado o ciega al tirador.",
        "mago":"Prepara su hechizo. Silencio o Disipar cancelan la carga; agota sus PM.",
        "curandero":"Cura al aliado más herido; tiene PM limitados. Silencio, foco de ataques o control.",
        "saboteador":"Alterna veneno, ceguera y lentitud. Limpia estados y elimina primero al saboteador.",
        "monje":"Se concentra y descarga dos golpes. Debilidad y guardia reducen ambos.",
        "bestia":"Acecha al herido y causa sangrado. Cubrir y limpiar evitan la presión.",
        "maquinista":"Carga un disparo sin elemento. Rompe la preparación; sus disparos consumen PM.",
        "oscuro":"Alterna drenaje de vida y maldición. Purifica, silencia o usa protección mágica.",
    }
    _rep_crear_original=crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        e=_rep_crear_original(eid,nivel_objetivo)
        if e.nivel>=7 and not e.es_jefe and not getattr(e,'ai_profile',None):
            e.hp_max=max(1,int(e.hp_max*1.4));e.hp=e.hp_max
        return e
    def repertorio_pista(actor):
        perfil=getattr(actor,"ai_profile",None)
        if perfil and (perfil.startswith("cueva_roca_") or perfil.startswith("fauna_norte_")):
            return "Observa su preparación; la fauna local conserva su táctica propia. Mazas y magia penetran mejor la roca." if getattr(actor,"resistencia_roca",False) else "Observa su preparación y limpia el estado que provoca."
        return REP_PISTAS.get(getattr(actor,"job",None),"Rival especial: observa sus anuncios y el orden de acciones.")

    def repertorio_rival(actor,vivos):
        provocadores=[h for h in vivos if "provocar" in h.estados]
        return renpy.random.choice(provocadores or vivos)

    def repertorio_golpe(actor,objetivo,mult=1.,golpes=1,estado=None,prob=.4):
        m={"id":"enemigo_golpe","nombre":"Golpe","nivel":1,"mp":0,"tipo":"tecnica","fisica":True,"repertorio":True,"multiplicador":mult,"golpes":golpes,"estado":estado,"prob":prob}
        return ejecutar_magia(actor,m,objetivo)

    _rep_ia_original = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        vivos=heroes_vivos()
        if not vivos: return "No hay objetivo."
        # Silencio tiene efecto real también sobre las IA antiguas que restaban PM a mano.
        perfil=getattr(actor,"ai_profile",None)
        if "silencio" in actor.estados and getattr(actor,"job",None) in ("mago","curandero","oscuro","maquinista"):
            actor.rep_carga=False
            return actor.nombre+" está silenciado y ataca: "+repertorio_golpe(actor,repertorio_rival(actor,vivos))
        if actor.es_jefe or perfil or actor.nivel < 7:
            return _rep_ia_original(actor)
        job=getattr(actor,"job","guerrero")
        actor.rep_turno=getattr(actor,"rep_turno",0)+1
        fase=(actor.rep_turno-1)%3
        objetivo=repertorio_rival(actor,vivos)
        if job in ("ladron","arquero","bestia") and not any("provocar" in h.estados for h in vivos):
            objetivo=min(vivos,key=lambda h:float(h.hp)/max(1,h.hp_max))
        if job in ("mago","maquinista"):
            if actor.mp>=4 and not getattr(actor,"rep_carga",False) and fase==0:
                actor.rep_carga=True
                actor.rep_objetivo=objetivo.pid
                return "%s prepara %s contra %s. Silencio o Disipar interrumpen la carga."%(actor.nombre,"su cañón" if job=="maquinista" else "su hechizo",objetivo.nombre)
            if getattr(actor,"rep_carga",False):
                actor.rep_carga=False
                objetivo=next((h for h in vivos if h.pid==getattr(actor,"rep_objetivo",None)),objetivo)
                m=dict(MAGIA_PROTA.get(actor.elemento,MAGIA_PROTA['fuego'])[0])
                m.update(mp=4,multiplicador=1.15,poder=8)
                if job=="maquinista": m.update(no_elemental=True,estado=None)
                return actor.nombre+" descarga: "+ejecutar_magia(actor,m,objetivo)
        elif job=="curandero":
            aliados,_=repertorio_bandos(actor)
            heridos=[e for e in aliados if e.vivo and e.hp<e.hp_max*.7]
            if heridos and actor.mp>=5:
                return actor.nombre+" cura a su aliado: "+ejecutar_magia(actor,next(m for m in MAGIAS['mira'] if m['id']=='cura'),min(heridos,key=lambda e:float(e.hp)/e.hp_max))
            if fase==0 and actor.mp>=5:
                m={"tipo":"apoyo","mp":5,"efecto":"escudo","repertorio":True}
                return actor.nombre+" protege: "+ejecutar_magia(actor,m,actor)
        elif job=="tanque" and fase==0:
            aplicar_estado_obj(actor,"cubrir",3)
            actor.defendiendo=True
            return actor.nombre+" cubre a sus aliados. Disipa o usa daño de área."
        elif job in ("berserker","monje","arquero"):
            if fase==0:
                actor.rep_carga_fisica=True
                actor.rep_objetivo=objetivo.pid
                if job=="berserker": aplicar_estado_obj(actor,"vulnerable",2)
                return "%s prepara un ataque contra %s. Protege al objetivo o interrumpe al atacante."%(actor.nombre,objetivo.nombre)
            if getattr(actor,"rep_carga_fisica",False):
                actor.rep_carga_fisica=False
                objetivo=next((h for h in vivos if h.pid==getattr(actor,"rep_objetivo",None)),objetivo)
                return actor.nombre+" descarga: "+repertorio_golpe(actor,objetivo,1.5 if job=='berserker' else .8 if job=='monje' else 1.3,2 if job=='monje' else 1)
        elif job=="ladron" and fase==0:
            aplicar_estado_obj(actor,"vuelo",3)
            return actor.nombre+" toma una postura evasiva. Magia o golpes certeros evitan sus fintas."
        elif job=="saboteador" and fase!=2:
            estado=("veneno","ceguera","pesado")[actor.rep_turno%3]
            m={"tipo":"debuff","mp":3,"estado":estado,"prob":.65,"repertorio":True}
            if actor.mp>=3: return actor.nombre+": "+ejecutar_magia(actor,m,objetivo)
        elif job=="oscuro" and actor.mp>=5:
            m={"tipo":"ofensiva","elemento":"sombra","mp":5,"poder":8,"drenaje":.25,"estado":"maldicion","repertorio":True}
            return actor.nombre+" drena: "+ejecutar_magia(actor,m,objetivo)
        elif job=="guerrero" and fase==0:
            return actor.nombre+" presiona: "+repertorio_golpe(actor,objetivo,.85,estado="vulnerable",prob=.5)
        elif job=="bestia" and fase==0:
            return actor.nombre+" muerde: "+repertorio_golpe(actor,objetivo,.9,estado="sangrado",prob=.5)
        return actor.nombre+" ataca: "+repertorio_golpe(actor,objetivo)
