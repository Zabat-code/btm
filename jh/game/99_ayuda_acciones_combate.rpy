# Presentation only: descriptions and costs use the same bottom HUD rectangle.
init 1250 python:
    def ayuda_idioma(es,en):
        return en if _preferences.language=='english' else es

    AYUDA_COMBOS = {
        'kael_mira_auxilios':('Cura a todos los aliados vivos con la potencia de Cura de Mira. No reanima.','Heals all living allies using Mira\'s Heal potency. Does not revive.'),
        'kael_mira_dorian':('Combina los ataques iniciales de [player_name!q], Mira y Dorian contra un enemigo, conservando sus elementos y efectos.','Combines the opening spells of [player_name!q], Mira and Dorian against one enemy, keeping their elements and effects.'),
        'kael_dorian_acero':('Dos golpes fisicos contra un enemigo, uno de cada participante, con potencia aumentada.','Two strengthened physical hits against one enemy, one from each participant.'),
        'kael_sable_escuela':('Sable intenta dos golpes criticos y [player_name!q] dos golpes normales contra un enemigo.','Sable attempts two critical hits and [player_name!q] two normal hits against one enemy.'),
        'kael_theron_comparacion':('[player_name!q] ejecuta un golpe crítico y Theron lanza dos hechizos. Cada componente respeta sus afinidades.','[player_name!q] delivers a critical strike and Theron casts two spells. Each component respects affinities.'),
        'kael_elyra_objetos':('Consume una unidad y permite dos usos de una runa elemental, poción o antídoto. El segundo uso puede omitirse si no queda objetivo.','Consumes one unit and allows two uses of an elemental rune, potion or antidote. The second use may be skipped if no target remains.'),
        'kael_wren_prisa':('Prisa para todos los aliados vivos durante tres acciones. No consume objetos.','Haste for all living allies for three actions. Consumes no items.'),
        'dorian_mira':('Cura ligera y Proteger para todos los aliados vivos.','Light healing and Protect for all living allies.'),
        'mira_wren':('Cura a todos los aliados vivos y purifica sus estados. No reanima.','Heals all living allies and purifies their statuses. Does not revive.'),
        'dorian_theron':('Aumenta la Fuerza de todos los aliados vivos.','Raises Strength for all living allies.'),
        'mira_theron':('Aplica Frío y Quemadura a todos los enemigos que admitan esos estados.','Applies Chill and Burn to all enemies that are susceptible.'),
        'dorian_wren':('Proteger y Coraza para todos los aliados vivos.','Protect and Shell for all living allies.'),
        'sable_elyra':('Aplica Vulnerable y Ceguera a los enemigos que admitan esos estados.','Applies Vulnerable and Blindness to susceptible enemies.'),
        'elyra_theron':('Aplica Debilidad y Desorientación a los enemigos que admitan esos estados.','Applies Weakness and Disorientation to susceptible enemies.'),
        'triple_acero':('Tres golpes fisicos contra un enemigo: Dorian, Sable y [player_name!q].','Three physical hits against one enemy: Dorian, Sable and [player_name!q].'),
        'triple_arcana':('Un componente mágico por participante contra un enemigo. Respeta debilidades, resistencias y absorciones de cada elemento.','One magic component per participant against one enemy. Respects each element\'s weaknesses, resistances and absorption.'),
        'triple_luz':('Cura al grupo vivo y [player_name!q] ejecuta un golpe físico. No reanima ni limpia estados.','Heals the living party and [player_name!q] makes a physical strike. Does not revive or cleanse statuses.'),
        'triple_caza':('Tres ataques fisicos; aplica Debilidad y Vulnerable durante tres acciones si el rival los admite.','Three physical attacks; inflicts Weakness and Vulnerable for three actions when the enemy is susceptible.'),
        'triple_amparo':('Proteger, Fuerza y Precisión al equipo vivo durante tres acciones. No consume objetos ni reanima.','Protect, Strength and Accuracy for the living party for three actions. Does not consume items or revive.'),
    }
    AYUDA_ULTIMAS = {
        'ultimate_mira':('Ataque de agua a todos los enemigos con posibilidad de Frio; restaura un 25% de PV a los aliados vivos.','Water attack against all enemies with a chance of Chill; restores 25% HP to living allies.'),
        'ultimate_wren':('Reanima aliados caidos y restaura un 60% de PV; purifica estados del grupo.','Revives fallen allies and restores 60% HP; purifies party statuses.'),
        'ultimate_elyra':('Purifica estados y otorga Prisa y Foco a los aliados vivos.','Purifies statuses and grants Haste and Focus to living allies.'),
        'ultimate_theron':('Ataque mágico no elemental de gran potencia contra un enemigo.','A powerful non-elemental magic attack against one enemy.'),
        'ultimate_sable':('Otorga Prisa, Precisión y Fuerza a los aliados vivos durante tres acciones.','Grants Haste, Accuracy and Strength to living allies for three actions.'),
        'ultimate_dorian':('Proteger y Coraza al grupo vivo; Dorian adopta Cubrir.','Protect and Shell for the living party; Dorian takes a Cover stance.'),
        'ultimate_prota':('Ataque potente del elemento del Don y su estado asociado cuando corresponda.','A powerful attack using the Gift\'s element and its associated status where applicable.'),
    }

    def ayuda_magia(actor,m):
        cost='%s %s' % (m.get('mp',0),ayuda_idioma('PM','MP'))
        if m.get('tipo')=='analizar':
            cost=ayuda_idioma('Especie nueva: 2 PM. Consultar notas conocidas: gratis.','New species: 2 MP. Reviewing known notes: free.')
        desc=m.get('descripcion','')
        if not desc and m.get('tipo') in AYUDA_ULTIMAS:
            desc=ayuda_idioma(*AYUDA_ULTIMAS[m['tipo']])
        if not desc:
            target=ayuda_idioma('todos los enemigos','all enemies') if m.get('area') else ayuda_idioma('un enemigo','one enemy')
            element=localize_presentation(m.get('elemento',''))
            desc=ayuda_idioma('Daño mágico de %s contra %s.','%s magic damage against %s.') % (element,target)
            if m.get('estado'):
                desc+=' '+ayuda_idioma('Puede aplicar ','May inflict ')+localize_presentation(m['estado']).replace('_',' ')+'.'
        desc=localize_presentation(desc).split('Caso confirmado')[0].split('Confirmed case')[0].strip()
        if not repertorio_usable(actor,m):
            cost+=' · '+ayuda_idioma('No disponible: revisa PM, estados y arma.','Unavailable: check MP, statuses and weapon.')
        return {'cost':cost,'description':localize_presentation(desc)}

    def ayuda_objeto(actor,item):
        stock=store.inventario.get(item,0)
        desc=DESCRIPCIONES_ITEMS_NARRATIVOS.get(item,'')
        bases={
            'pocion':('Recupera el 30% de PV máximos de un aliado vivo (minimo 30). No reanima.','Restores 30% of a living ally\'s maximum HP (minimum 30). Does not revive.'),
            'eter':('Recupera el 25% de PM máximos de un aliado (minimo 20).','Restores 25% of an ally\'s maximum MP (minimum 20).'),
            'antidoto':('Quita veneno, quemadura, sangrado, ceguera y barro adherido. No cura PV ni todas las maldiciones.','Removes poison, burn, bleeding, blindness and mud. Does not restore HP or remove every curse.'),
        }
        if item in bases:desc=ayuda_idioma(*bases[item])
        if not desc and item.startswith('runa_'):
            el=item[5:];desc=ayuda_idioma('Invoca el elemento %s contra un enemigo. Respeta sus afinidades.','Invokes %s against one enemy. Respects elemental affinities.') % localize_presentation(el)
        if not desc:desc=ayuda_idioma('Objeto de combate.','Combat item.')
        cost=ayuda_idioma('Consume 1 unidad · Disponibles: %d · No gasta PM.','Consumes 1 unit · Available: %d · No MP cost.') % stock
        if item=='bateria':cost+=' '+ayuda_idioma('Requiere desfibrilador o a Wren.','Requires a defibrillator or Wren.')
        return {'cost':cost,'description':localize_presentation(desc)}

    def ayuda_objeto_elyra(actor,elyra,item):
        info=ayuda_objeto(actor,item)
        mp=8 if item in RUNAS_COMBO_ELYRA else 6
        info['cost']=ayuda_idioma('[player_name!q]: 0 PM · Elyra: %d PM · Consume 1 unidad; permite 2 usos.','[player_name!q]: 0 MP · Elyra: %d MP · Consumes 1 unit; allows 2 uses.') % mp
        return info

    def ayuda_combo(actor,c):
        cost=localize_presentation(descripcion_combo(c))
        if _preferences.language=='english':cost=cost.replace(' PM',' MP')
        if c['id']=='kael_elyra_objetos':
            cost=ayuda_idioma('[player_name!q]: 0 PM · Elyra: 6 PM (remedios) / 8 PM (runas) · Consume 1 objeto; hasta 2 usos.','[player_name!q]: 0 MP · Elyra: 6 MP (remedies) / 8 MP (runes) · Consumes 1 item; up to 2 uses.')
        cost+=' · '+ayuda_idioma('1 turno por participante.','1 turn per participant.')
        pair=AYUDA_COMBOS.get(c['id'])
        desc=ayuda_idioma(*pair) if pair else localize_presentation(c.get('descripcion',''))
        if c.get('tipo')=='dual' and c['id']!='mira_wren':desc+=' '+ayuda_idioma('Duracion: %d acciones.','Duration: %d actions.') % (1+c.get('tier',1))
        return {'cost':cost,'description':desc}

screen battle_action_help(info, empty_text):
    frame:
        id 'combat-action-help'
        xpos 24 ypos 548 xsize 566 ysize 116
        background marco_combate_don(566,116)
        padding (34,14)
        viewport:
            xsize 498 ysize 88
            mousewheel True draggable True
            vbox:
                spacing 4
                if info:
                    text info['cost'] id 'combat-action-cost' size 15 color acento_interfaz_combate() xmaximum 494
                    text info['description'] id 'combat-action-description' size 15 color '#f2e6d2' xmaximum 494
                else:
                    text empty_text size 16 color '#d8d0bf' xmaximum 494
