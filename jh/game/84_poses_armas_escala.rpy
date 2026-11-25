# Poses por familia y escala común: no adaptar cada pose a una caja distinta.
init 990 python:
    import json as _poses_json
    POSES_ARMAS_DIR = "images/sprites/combate/armas/poses-v2/"
    POSES_ARMAS = _poses_json.loads(renpy.file(POSES_ARMAS_DIR+"recortes.json").read())
    POSES_INDICES = {"base":0,"ataque":1,"defensa":2,"magia":3,"dano":4,"recuperacion":5}
    class MascaraPoseArma(renpy.Displayable):
        def __init__(self, puntos, ancho, alto, **kwargs):
            super(MascaraPoseArma,self).__init__(**kwargs)
            self.puntos=puntos;self.ancho=ancho;self.alto=alto
        def render(self,width,height,st,at):
            r=renpy.Render(self.ancho,self.alto)
            r.canvas().polygon("#ffffff",self.puntos)
            return r

    RITUAL_MASCARAS = _poses_json.loads(renpy.file(RITUAL_DIR+"mascaras_actores.json").read())
    def recorte_ritual_actor(archivo, indice):
        x,y,w,h = RITUAL_CROPS[archivo][indice]
        recorte = im.Crop(ritual_ruta(archivo),(x,y,w,h))
        if archivo in RITUAL_MASCARAS:
            recorte = AlphaMask(recorte, MascaraPoseArma(RITUAL_MASCARAS[archivo][indice],w,h))
        return recorte

    for _familia, _datos in POSES_ARMAS.items():
        for _pose,_indice in POSES_INDICES.items():
            if _indice >= len(_datos["recortes"]): continue
            _x,_y,_w,_h=_datos["recortes"][_indice]
            _sprite_pose=im.Crop(POSES_ARMAS_DIR+_datos["archivo"],(_x,_y,_w,_h))
            if _datos.get("mascaras"):
                _sprite_pose=AlphaMask(_sprite_pose,MascaraPoseArma(_datos["mascaras"][_indice],_w,_h))
            renpy.image("kael_arma_%s_%s"%(_familia,_pose),_sprite_pose)

    def kael_pose_arma(actor, pose="base"):
        familia=ARMAS_MAPEADAS.get(actor.arma,actor.arma)
        if familia not in POSES_ARMAS: return None
        if POSES_INDICES.get(pose,0)>=len(POSES_ARMAS[familia]["recortes"]):pose="base"
        return "kael_arma_%s_%s"%(familia,pose)

    _poses_imagen_previa=imagen_combate
    def imagen_combate(img,ancho,alto):
        if isinstance(img,str) and img.startswith("kael_arma_"):
            familia=img.split("_")[2];datos=POSES_ARMAS[familia]
            # Igual zoom en todas las poses, aunque el arma apunte hacia arriba.
            escala=min(float(alto),315.)/max(1,datos["alto_base"])
            return Transform(renpy.get_registered_image(img),zoom=escala)
        return _poses_imagen_previa(img,ancho,alto)

    _poses_sprite_previo=sprite_pose_combate
    def sprite_pose_combate(actor):
        if store.ritual_actor_activo is actor:
            return _poses_sprite_previo(actor)
        if actor in store.combo_actores_activos:return _poses_sprite_previo(actor)
        if actor.pid=="prota" and not actor.es_enemigo:
            pose=getattr(actor,"pose_arte",None) or ("defensa" if actor.defendiendo else "base")
            nuevo=kael_pose_arma(actor,pose)
            if nuevo:return nuevo
        return _poses_sprite_previo(actor)

    _poses_ritual_disponible=ritual_pose_disponible
    def ritual_pose_disponible(actor):
        if actor.pid=="prota" and not actor.es_enemigo:return kael_pose_arma(actor) is not None
        return _poses_ritual_disponible(actor)

    _poses_ritual_previo=ritual_pose
    def ritual_pose(actor,paso):
        if actor.pid=="prota" and not actor.es_enemigo:
            return imagen_combate(kael_pose_arma(actor,"magia" if paso in (1,2,3,4) else "base"),205,395)
        archivo,orden=RITUAL_POSES[actor.pid];indice=orden[min(paso,len(orden)-1)]
        if actor.pid=='wren' and paso==4:archivo='wren-liberacion-v3.webp';indice=0
        if actor.pid=='sable' and paso==5:archivo='sable-recovery-v3.webp';indice=0
        if actor.pid=='ysolda' and paso in (2,3,4):archivo='ysolda-poses-v3.webp'
        x,y,w,h=RITUAL_CROPS[archivo][indice]
        alto_base=renpy.render(imagen_combate(actor.img,205,395),1280,720,0,0).get_size()[1]
        h0=RITUAL_CROPS[archivo][0][3]
        factor=.84 if actor.pid=='mira' else .80 if actor.pid=='ysolda' and paso in (2,3,4) else .95 if actor.pid in ('theron','wren','elyra','sable') else 1.
        return Transform(recorte_ritual_actor(archivo,indice),zoom=factor*float(alto_base)/max(1,h0))

    def magia_aura_permitida(actor):
        if not actor.es_enemigo:return True
        pid=getattr(actor,"db_id",None) or actor.pid or ""
        return pid.startswith(("ladron","ld_","soldado","mago","bandido","pirata","cultista","sectario")) or actor.img in ("soldado1","sable1","destigio1","occam1","hector1")

init 990 python:
    # Mantener el identificador del enemigo para partidas y bestiario existentes.
    renpy.image("ladron_muelle1", "images/enemigos/ladron-anime-v2.webp")
