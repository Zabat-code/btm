# Herramienta local de revisión; no altera una partida normal.
init python:
    QA_CARAS = {"sable": (370, 100, 160, 180), "theron": (460, 95, 160, 180), "wren": (405, 95, 160, 180), "elyra": (475, 95, 160, 180), "bram": (405, 60, 160, 180), "dorian": (380, 90, 160, 180), "mira": (465, 135, 160, 180)}
    def qa_archivo_cara(pid, expr):
        if renpy.os.environ.get("BTM_FACES_FIXED") == "1":
            return "images/sprites/expresiones_corregidas/%s/%s.png" % (pid, expr)
        if pid == "mira":
            expr = {"enojado": "enojada", "sorprendido": "sorprendida"}.get(expr, expr)
        return "images/sprites/%s_expresiones/%s.png" % (pid, expr)

screen qa_caras(pid):
    add Solid("#d7ceb9")
    text pid.upper() xpos 30 ypos 35 color "#161616" size 36
    hbox:
        xpos 15
        ypos 120
        spacing 10
        for expr in ("neutral", "feliz", "triste", "enojado", "sorprendido"):
            vbox:
                spacing 18
                text expr color "#161616" size 22
                add Transform(im.Crop(qa_archivo_cara(pid, expr), QA_CARAS[pid]), zoom=1.5)
    timer .5 action Function(qa_captura, "caras-" + pid)
    timer .8 action Return()

label qa_caras_todas:
    $ _pid_caras = "sable"
    call screen qa_caras("sable")
    call screen qa_caras("theron")
    call screen qa_caras("wren")
    call screen qa_caras("elyra")
    call screen qa_caras("bram")
    call screen qa_caras("dorian")
    call screen qa_caras("mira")
    $ renpy.quit()
