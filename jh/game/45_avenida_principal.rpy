# Avenida propia, 5 de octubre de 2026. Tarde: filtro compartido existente.
image bg_avenida_principal = ConditionSwitch(
    "bloque == 'noche'", Transform("images/bg/bg_avenida_principal-acuarela-noche-v1.webp", xysize=(1280, 720)),
    "True", Transform("images/bg/bg_avenida_principal-acuarela-dia-v1.webp", xysize=(1280, 720)))

init 110 python:
    NODOS["avenida_principal"]["bg"] = "bg_avenida_principal"
