"""Compilar guion propio y propuestas V2 en datos compartidos de juego/revisión.

No genera ilustraciones. Los personajes reciben marcadores con nombre mediante
generar_placeholders.py; los encuentros utilizan criaturas ya ilustradas.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'game/python-packages'))
from nombres_regionales import aplicar_nombres_regionales
FUENTES = Path('/home/gerardo/Desktop/BRAVIESTALE_PROPUESTAS_CONTINUACION')
PERSONAJES = {}
REPARTO = {}
ARCOS = {}


def vecino(pid, nombre, nodo, oficio, frase, segunda, ciudad=None):
    if pid in PERSONAJES:
        raise ValueError('Personaje repetido: ' + pid)
    PERSONAJES[pid] = dict(nombre=nombre, nodo=nodo, oficio=oficio,
        ciudad=ciudad, frases=[frase, segunda], arte='marcador',
        autoridad='Nuevo enlace para revisión de Gerardo')
    REPARTO.setdefault(nodo, []).append(pid)


def guion(texto, foco):
    resultado = []
    for linea in texto.strip().splitlines():
        voz, frase = linea.strip().split('|', 1)
        voz = foco[0] if voz == 'F' else foco[1] if voz == 'S' else voz
        resultado.append([voz, frase.strip()])
    return resultado


def arco(mid, foco, nodos, dialogos, opciones, *, decision=2, requiere=(),
         condiciones=(), encuentro=None, etapa_encuentro=2, revisita=None):
    foco = foco.split(',')
    assert len(nodos) == len(dialogos) == 4, mid
    escenas = [dict(nodo=nodo, lineas=guion(texto, foco))
               for nodo, texto in zip(nodos, dialogos)]
    escenas[decision]['opciones'] = [dict(id=clave, texto=titulo,
        lineas=guion(respuesta, foco)) for clave, titulo, respuesta in opciones]
    if encuentro:
        escenas[etapa_encuentro]['encuentro'] = encuentro
    ARCOS[mid] = dict(foco=foco, escenas=escenas, requiere=list(requiere),
        condiciones=list(condiciones), revisitas=guion(revisita or
        'F|Todavía me acuerdo de aquella visita. Ahora puedo contarte cómo siguió.', foco))


def poblacion(fuentes, mundo):
    hogares = {
        'vico_ballenar':'bal_senales', 'leda_ballenar':'muelle_ballenar',
        'amaro_ballenar':'bal_boticaria', 'tessa_ballenar':'mercado_ballenar',
        'maura_rovena':'rov_herreria', 'gisel_rovena':'rov_registro',
        'rema_rovena':'rov_tejidos', 'eldan_rovena':'rov_embarcadero',
        'nela_wyndmere':'bahia_wyndmere', 'dima_wyndmere':'wyn_varadero',
        'bruna_wyndmere':'wyn_herreria', 'soren_wyndmere':'wyn_registro',
        'osa_lumensia':'lum_archivo', 'celin_lumensia':'lum_taberna',
        'eiran_lumensia':'lum_jardin', 'vela_lumensia':'lum_posada',
        'aeren_slevferia':'slv_archivo', 'varek_slevferia':'slv_taller',
        'selme_slevferia':'slv_recinto_aire', 'lurea_slevferia':'slv_posada',
        'ulda_extenia':'ext_herreria', 'nima_extenia':'ext_posada',
        'torven_extenia':'extenia', 'darel_extenia':'ext_registro',
        'asani_quazelia':'qaz_camino', 'temba_quazelia':'qaz_boticaria',
        'denko_quazelia':'qaz_posada', 'safira_quazelia':'qaz_oficina',
    }
    for pid, nodo in hogares.items():
        ruta = fuentes/'personajes'/(pid+'.md')
        texto = ruta.read_text()
        nombre = texto.splitlines()[0].removeprefix('# ')
        oficio = texto.split('## Identidad y función')[1].split(' Son indicaciones')[0].strip()
        voz = texto.split('**Muestra de diálogo propuesta:**')[1].split('\n')[0].strip(' «».')
        personalidad = texto.split('## Personalidad y voz')[1].split('**Deseo:**')[0].strip()
        deseo = texto.split('**Deseo:**')[1].split('\n')[0].strip()
        deseo_voz = deseo.replace('por su trabajo','por mi trabajo').replace('cuando él no esté','cuando yo no esté').replace('que su oficio','que mi oficio').replace('a sus habitantes','a quienes los usan')
        vecino(pid,nombre,nodo,oficio,voz,'Hoy quiero ' + deseo_voz[0].lower() + deseo_voz[1:] + '.',mundo['nodos'][nodo]['region_campana'])
        PERSONAJES[pid].update(personalidad=personalidad,fuente=str(ruta.relative_to(fuentes)),
            autoridad='Propuesta V2 adaptada; revisar diálogos en JH')

    # Cada lugar tiene sus trabajadores/visitantes, no copias simultáneas del
    # mismo vecino. Quienes pertenecen al canon se conservan en su módulo.
    fichas = {
      'BAL': [
        ('muelle_ballenar','Senae','auxiliar de carga','Leda revisa las tablas. Yo despejo la carga para que pueda llegar a ellas.','Si encontramos una carta sin entregar, vuelve al registro antes de que parta el barco.'),
        ('puerto_ballenar','Iria','repartidora','Si buscas el consejo, al norte de la plaza está el registro. Sigue al norte desde allí.','Reconozco las calles por las puertas que me abren. Las ventanas cambian demasiado.'),
        ('puerto_ballenar','Naldo','vecino pescador','Mi casa no huele a pescado. Huele a pescado de ayer; hay diferencia.','Antes podía salir solo. Ahora espero al compañero de la otra barca.'),
        ('bal_registro','Bela','registradora','Dejo los avisos de búsqueda a la vista. Una noticia confirmada lleva fecha y procedencia.','Alguien tiene que distinguir lo que sabemos de lo que nos gustaría saber.'),
        ('bal_registro','Eume','mensajera','Tengo una carta para el dispensario; una esquina rota tapó el nombre de Amaro.','Si el destinatario no está, regreso al registro. No dejo una carta importante bajo una piedra.'),
        ('bal_boticaria','Neris','sanitaria de turno','Amaro recibe y organiza; las recetas las reviso yo. Hoy hacemos el relevo entre menos manos.','Puedo atender aquí, pero no abandonar el puesto para otro viaje.'),
        ('taberna_ballenar','Leris','vecina','Coral guarda una mesa larga para quien no quiere cenar solo.','Mi hermana sigue desaparecida. Hoy prefiero compañía a otra teoría.'),
        ('taberna_ballenar','Nay','ayudante de cocina','Coral pregunta por el hambre antes de preguntar por el viaje. Yo traigo el pan.','Miro puede contar su historia mientras cortamos; así la sopa no se enfría esperando el final.'),
        ('bal_posada','Juna','posadera','Puedes descansar en la posada. Te diré el precio antes de darte la llave.','La habitación de arriba oye el muelle. A algunos les ayuda; otros piden tapones.'),
        ('bal_posada','Bento','viajero','Venía a vender cuerdas. Me quedé cuando nadie sabía si mi barco volvería a salir.','Una cama limpia me hizo falta antes que un consejo.'),
        ('bal_herreria','Odel','herrero naval','Una bisagra torcida se nota cuando la puerta empieza a bailar con el barco.','Armas y equipo se revisan aquí. Los milagros no caben en mi horno.'),
        ('bal_herreria','Lisel','aprendiz','Marco cada pieza terminada con una raya. Dos rayas si alguien comprobó mi trabajo.','Pensé que preguntar me haría parecer lenta. Arreglar lo que hice mal tardó mucho más.'),
        ('templo_ballenar','Calen','cuidador del templo','Para ayuda ordinaria puedes hablar conmigo. Las puertas interiores conservan sus propios requisitos.','No prometo que el Agua responda igual a todos. Sí puedo ofrecerte un banco.'),
        ('templo_ballenar','Toria','devota','Traje sopa para el relevo del dispensario. No quiero que vuelvan a olvidarse de comer.','Cuando termine la limpieza de la noche, tendremos un momento de silencio.'),
        ('bal_camino','Isen','guardacostas','El sendero sigue hacia la costa abierta al este. Desde la boticaria llegas por el oeste.','Fuera de los caminos protegidos hay criaturas. Regresa por donde viniste si necesitas prepararte.'),
        ('bal_camino','Runa','recolectora','No salto a las piedras oscuras: una ola cambia el agarre antes de que la veas.','Las huellas pequeñas junto a las redes tampoco son de un niño.'),
        ('mercado_ballenar','Otil','pescadero','Tessa pesa mi entrega delante de mí. Así los dos sabemos qué discutimos.','Me sirve más una balanza honrada que una promesa muy elegante.'),
        ('bal_consejo','Selda','ayudante del consejo','El jefe recibe solicitudes verificadas. No necesitas terminar los favores del puerto para verlo.','La lista de desaparecidos llega antes que las respuestas. Intento que no llegue antes que la comida.'),
        ('bal_consejo','Falen','enlace de suministros','Puedo organizar un envío cuando el consejo lo apruebe. No hemos dejado de atender Ciudadela.','No hay un saco capaz de contener todo lo que hace falta; enviamos lo que conseguimos.'),
        ('bal_senales','Nuban','vigía de relevo','El puesto está al este de la playa. Siempre anoto quién encendió cada señal.','Una segunda mirada vale más que mi orgullo.'),
      ],
      'ROV': [
        ('caleta_rovena','Enia','panadera','El registro queda al norte; el embarcadero, al sur. Entre ambos está casi toda mi clientela.','Una fila para pan se parece a una reunión hasta que alguien pregunta por la sopa.'),
        ('caleta_rovena','Telio','carpintero','Rovena tiene talleres pequeños. Cada mano que falta se nota en las puertas sin terminar.','No todos los que van a la reunión creen lo mismo. Escúchalos antes de suponer.'),
        ('rov_registro','Ada','encargada de relevo','Puedo cubrir a Gisel una tarde. Dejamos las tareas anotadas y preguntamos lo que falte.','Hacerlo de otra manera no significa dejar de hacerlo.'),
        ('rov_boticaria','Yara','boticaria','Reviso los recipientes de Maura antes de guardar preparados. Una grieta no se vuelve segura al pintarla.','Los sanadores desaparecieron; las consultas que siguen llegando, no.'),
        ('rov_boticaria','Len','distribuidor','Reparto lo que el personal prepara. No cambio una dosis porque el frasco pese poco.','Gisel me enseñó a preguntar dos veces por el nombre.'),
        ('rov_taberna','Resta','tabernera','Hablar del mar abre el apetito. Discutir de todo lo demás también.','Si alguien busca compañía, le dejo una silla; si busca silencio, la otra mesa.'),
        ('rov_taberna','Naro','pescador','El ferry de Eldan no es un barco de aventuras. Es cómo llegamos al otro lado a trabajar.','Una hora nueva cambia el día entero de quien va andando.'),
        ('rov_embarcadero','Irsa','pasajera','El aviso nuevo estaba solo dentro de la oficina. Yo esperaba aquí.','No quiero trato especial. Quiero poder enterarme del horario.'),
        ('rov_posada','Meva','posadera','La casa de Wren queda al norte de aquí. Pregunta antes de llamar; Ralf necesita descansos.','Puedes dormir en la posada sin contarme por qué te cuesta.'),
        ('rov_posada','Haden','contador de suministros','Meva comparte el relevo de las habitaciones. Yo reviso que cada huésped encuentre las indicaciones.','No hago que una persona vuelva a explicar su necesidad para llenar otra lista.'),
        ('rov_herreria','Nolen','auxiliar de taller','Maura reserva esta mesa para los recipientes; el fogón de metal queda aparte.','Si un taller comparte techo, también necesita compartir avisos.'),
        ('rov_templo_tierra','Luria','cuidadora','Nos faltó un libro y nos sobran preguntas. El templo de Tierra sigue atendiendo a la gente.','Los objetos que faltan no convierten a todos los fieles en sospechosos.'),
        ('rov_templo_tierra','Cair','vecino','Traje los paños limpios; para la copia de textos hay que preguntar en el registro.','Me siento aquí hasta que baja el ruido de fuera.'),
        ('rov_camino','Sira','guía de costa','Al este está la costa de almacenes; la pasarela queda al sur. Conserva una salida.','Desde aquí se ven las entradas. Lo que pase dentro ya hay que comprobarlo.'),
        ('rov_camino','Belda','arrier a','Las cajas sanas hacen un ruido distinto al cargarlas. Las muy calladas llevan vidrio.','Nunca empleo un animal para probar si el camino es seguro.'),
        ('rov_tejidos','Vena','clienta','Rema me arregló esta manga. No le pregunté por qué aquella semana solo tenía tela oscura.','Prefiero hacerle la pregunta a ella que repetir lo que me contaron.'),
        ('rov_reunion','Orla','organizadora de reunión','Entra como se entra siempre: primero escucha, luego pregunta por el traslado.','Algunos vienen por la fe; otros porque les ofrecieron ayuda. No son la misma cosa.'),
        ('rov_reunion','Fedir','asistente','No conozco a quienes organizan los viajes. Solo me dijeron que anotara los nombres.','Cuando alguien pregunta por una fecha, me mandan repartir otro folleto.'),
        ('rov_salida_trasera','Taris','almacenera','Gisel y Eldan tienen llave de este almacén. La puerta debe quedar revisada por quien sale último.','Si algo entró, primero apartamos a la gente. La discusión puede esperar.'),
        ('rov_salida_trasera','Orbel','cargador','Puedo despejar la salida sin meterme a pelear con una bestia.','Un pasillo vacío y una puerta abierta también son parte de un buen plan.'),
        ('rov_casa_wren','Ilan','cuidador de relevo','Ayudo con lo cotidiano cuando Wren viaja. Ella decide el tratamiento con personal de atención.','Ralf suele pedir ver barcos. No todo lo que quiere hacer es ponerse en peligro.'),
        ('rov_casa_wren','Dava','vecina','Dejo la comida en la puerta cuando duermen. Dos golpes suaves bastan.','Si están paseando, puedo esperar. Nunca he entendido la prisa por interrumpir una buena tarde.'),
      ],
      'WYN': [
        ('bahia_wyndmere','Eda','repartidora de puerto','Nela mantiene las marcas de la costa. El varadero está al sur de la plaza.','Cuando cambia la marea, los recados llevan una vuelta más.'),
        ('wyn_registro','Lera','registradora','Soren anota llegadas. Yo le pregunto qué vio antes de copiar sus conclusiones.','No he comprado una segunda libreta para los rumores.'),
        ('wyn_boticaria','Ona','boticaria','La sal que conserva pescado no sirve para improvisar tratamientos. Cada mesa tiene su oficio.','Anoto cuánto tardaron en volver, porque no todos cuentan igual el dolor.'),
        ('wyn_boticaria','Vesan','mensajero','Bruna manda los encargos con una cuerda de muestra. Se entiende mejor que su letra.','Un frasco roto sigue roto aunque llegue a tiempo.'),
        ('wyn_taberna','Amel','tabernero','Mis mesas aguantan redes mojadas y conversaciones largas. Ninguna de las dos va sobre el pan.','Sable puede regresar sin que todos le pidan una historia.'),
        ('wyn_taberna','Saira','pescadora','Dima cuenta nudos cuando los demás contamos monedas. Así nunca nos faltan los importantes.','Si la costa está cerrada, volver temprano también cuenta como trabajo.'),
        ('wyn_varadero','Ravel','operario de redes','Trabajo con Dima. Si estoy junto a la cuerda, puedo avisarle lo que él no ve abajo.','No me hace invencible saber nadar. A una corriente no le importa.'),
        ('wyn_posada','Velaine','posadera','La casa de Orin queda al norte. Aquí puedes descansar antes de ir.','No confundo a un huésped callado con uno desagradecido.'),
        ('wyn_posada','Orenna','viajera','Esperaré a que Bruna revise el torno. El viaje no se acorta por gritarle.','Me traje una historia para la noche. Aún no me sé el final.'),
        ('wyn_herreria','Avel','aprendiz de poleas','Bruna me hizo desarmar el nudo que dije que había comprobado. Ahora sé dónde mirar.','Puedo traer herramientas. No bajaré solo por quedar bien.'),
        ('wyn_templo','Halen','maestro sacerdote','Fael está en la taberna. Puede volver sin explicarme todo su cautiverio.','No le pido ser el de antes. Me gustaría verlo intentar algo acompañado.'),
        ('wyn_templo','Nor','cuidador','Hay agua caliente y un banco. La atención del viaje no exige una historia heroica.','El templo sigue abierto para quien necesita atención o un lugar tranquilo.'),
        ('wyn_templo','Lenae','vecina','Vengo a doblar ropa limpia. Escucharé si quieres hablar mientras trabajo.','Orin cocina para quienes llegan, no para un número fijo de invitados.'),
        ('wyn_camino','Cira','guardacostas','Al norte está el rompeolas; al este continúa la costa abierta. La base tiene accesos propios.','Una entrada escondida no convierte cada casa en guarida.'),
        ('wyn_camino','Feroa','viajera','Esperaba una vista del mar. Encontré escalones mojados: la vista costaba un poco más.','Regresaré por la plaza. Nela tiene razón sobre las piedras claras.'),
        ('wyn_rompeolas','Tala','guardiana de mareas','La corriente deja salir por este lado cuando baja. Si hay peligro, se avisa antes de entrar.','No uso desaparecidos para dar miedo; uso marcas de agua para explicar cuándo parar.'),
        ('wyn_rompeolas','Nurel','trabajador costero','Una caja pequeña no justifica quedarse al cambiar la marea.','Si pido auxilio desde el rompeolas, dime primero por dónde vamos a volver.'),
        ('wyn_casa_orin','Mera','vecina de Orin','Dejo esta cesta y me voy. Sable no necesita público para volver a casa.','Orin me la devolverá con comida si no me escapo deprisa.'),
        ('wyn_casa_orin','Sorel','repartidor','Traje el encargo de las redes. Puedo esperar fuera si están comiendo.','Marek siempre comprobaba el nudo antes de firmar. Lo aprendí viéndolo.'),
      ],
      'LUM': [
        ('lumenia','Tiria','vendedora de flores','El archivo queda al norte y el muelle al sur. Osa te dará direcciones actuales, si se las pides.','No cobro por explicar dónde queda una calle.'),
        ('lumenia','Iver','visitante','Buscaba una puerta del plano viejo. La persona que vive allí hoy me ofreció otra dirección.','Un recuerdo bonito puede ocupar mucho papel.'),
        ('lum_archivo','Yuren','archivero','Guardamos copias históricas y planos de uso por separado. Hoy parecía una distinción muy necesaria.','Si falta un nombre, preguntamos antes de inventarlo.'),
        ('lum_boticaria','Naire','boticaria','Eiran trae plantas identificadas. Las que nadie conoce se quedan fuera de los preparados.','Compartir un jardín no hace que todas sus hojas sean medicina.'),
        ('lum_boticaria','Ceria','aprendiz','Pongo las etiquetas antes de apartar los frascos. Si me equivoco, vuelvo a preguntar.','Mi letra no es hermosa, pero nadie tiene que adivinarla.'),
        ('lum_taberna','Uren','tabernero','Celin empieza por las canciones que le piden. Espero oír un día la que siempre interrumpe.','La mesa pequeña escucha mejor cuando el salón no le exige nada.'),
        ('lum_muelle','Narel','barquera','La corriente nos da horario, pero los viajeros necesitan que lo escribamos en palabras.','Osa dibuja el muelle como era. Yo le digo dónde se ata hoy.'),
        ('lum_muelle','Elenia','repartidora','Llevo instrumentos envueltos en mantas. La caja rígida no protege si la cuerda está mal puesta.','Celin paga la cuerda y después pregunta por ella tres veces.'),
        ('lum_posada','Risel','huésped','Vela y yo comprobamos qué habitación habíamos reservado. Una conversación corta habría ahorrado la sorpresa.','Compartir cuarto requiere que los dos queramos.'),
        ('lum_herreria','Darelien','artesano','Hago herrajes para casas e instrumentos. La pieza común de Celin cuesta menos que su preocupación.','No necesito saber la canción para arreglar la clavija.'),
        ('lum_herreria','Uria','aprendiz','Guardo las piezas viejas que todavía sirven, con una etiqueta que diga para qué.','Si la campana suena rara, primero revisamos qué se mueve.'),
        ('lum_templo','Aneth','cuidadora del campanario','Si subimos, será por un recorrido comprobado. Reparar la campana no abre por sí solo el recinto espiritual.','El sonido necesita que algo golpee bien; no otra melodía encima.'),
        ('lum_templo','Galen','vecino','Limpio las escaleras al final del día. Desde tres descansillos se oye dónde empieza el traqueteo.','El Viento tiene su templo. Yo tengo un cubo; cada cual empieza por lo suyo.'),
        ('lum_camino','Orian','cuidador de senderos','Al este están los patios exteriores. Vuelve a la boticaria por el oeste si necesitas prepararte.','La ruta de Osa distingue lo que aún existe de lo que merece recordarse.'),
        ('lum_camino','Feia','jardinera','Eiran me pidió ayudar y después rehízo todo. Espero que esta vez deje una fila en paz.','Puedo elegir una distancia entre plantas sin que sea un desafío a nadie.'),
        ('lum_casa_elyra','Lerisna','vecina','Dejo el recado fuera; la casa de Elyra no es una posada pública.','Si ha vuelto, tendrá derecho a decidir cuándo abrir.'),
        ('lum_casa_elyra','Oden','repartidor','Traje la correspondencia que había quedado con el archivo. No la abrí.','Un nombre en un sobre no es permiso para leerlo.'),
        ('lum_cementerio','Taren','cuidador','Puedo señalar una tumba; lo que cada persona desea contar frente a ella le pertenece.','Si van a poner una inscripción, comprueben el nombre con la familia.'),
        ('lum_cementerio','Iriael','visitante','Esta copia familiar puede aclarar la inscripción. No quiero que toda mi historia vaya a una placa.','Recordar a alguien y explicar su vida a extraños son cosas distintas.'),
        ('lum_jardin','Sela','voluntaria','Planté esta fila y Eiran la movió dos veces. Hoy intentaré preguntarle qué quiere conservar.','El patio cabe en más de un par de manos.'),
      ],
      'SLV': [
        ('slevferia','Arel','guía del umbral','El archivo recibe solicitudes al norte. La hospedería está al oeste, pasando la mesa común.','La cautela tiene sentido cuando también permite una respuesta.'),
        ('slevferia','Narea','habitante','Varek espera un permiso. Algunos vecinos quieren verlo trabajar; otros quieren entender primero lo que hará.','Aquí tampoco estamos todos de acuerdo.'),
        ('slv_archivo','Eleni','ayudante de archivo','Anoto quién puede responder, además de quién recibió el papel. Una solicitud no debería quedarse aquí para siempre.','Aeren conoce las reglas. Ojalá recuerde también por qué las tenemos.'),
        ('slv_boticaria','Nesel','boticaria','Podemos recibir una consulta sin prometer curación. Alindras revisa los casos de alteraciones.','La ayuda no depende de traer el parentesco correcto.'),
        ('slv_boticaria','Irel','auxiliar','Lurea prepara camas. Yo reviso si la persona necesita atención antes de mandar equipaje.','No trataré el cansancio como una falta de voluntad.'),
        ('slv_mesa_comun','Parel','cocinero','La mesa tiene sitio para visitantes si preguntan por las condiciones de la casa.','El guiso no se enfría más deprisa por una discusión sobre herramientas.'),
        ('slv_mesa_comun','Tinia','comensal','Escuché a Selme y Varek discutir la misma pieza. Creo que uno hablaba del soporte y la otra de la inscripción.','A veces sirve poner la pieza entre ambos y empezar de nuevo.'),
        ('slv_muelle','Caeren','barquero','La ruta queda escrita con punto de regreso. Después de tanta lluvia nadie quiere adivinar una orilla.','No niego un viaje para castigar a un visitante; lo detengo si no podemos volver.'),
        ('slv_muelle','Olea','viajera','Me indicaron una puerta cerrada y Lurea me buscó otra entrada seca.','Una alternativa concreta me ayudó más que una bienvenida larga.'),
        ('slv_posada','Hara','viajera acogida','Solo necesito dormir esta noche. Mañana hablaremos del resto.','Lurea preguntó qué podía sostener y yo pude responder.'),
        ('slv_taller','Virel','auxiliar de taller','Marco las herramientas prestadas. Selme presta algunas; Varek trae las suyas.','Dos oficios pueden compartir una mesa sin convertirse en uno solo.'),
        ('slv_recinto_aire','Calenia','lectora','Confié en esta copia. Si el comentario era de Selme, me habría servido saberlo.','No me molesta que siga habiendo dudas; me molesta descubrirlas después de citar la página.'),
        ('slv_camino','Isera','cuidadora de senderos','El bosque empieza al este. Lurea puede explicar las condiciones de la ruta protegida.','No llevar plantas del recinto es una condición del paseo, no un acertijo.'),
        ('slv_camino','Doren','recolector','Hoy solo recojo de las zonas autorizadas. Distingo el borde con esas piedras bajas.','Si el terreno cambia, prefiero preguntar que fingir que sigue igual.'),
        ('slv_alindras','Laeris','ayudante de atención','Puedes pedir una consulta para una alteración. Cuenta lo observado y lo que ya hicieron.','Alindras decide el tratamiento; yo organizo el turno.'),
        ('slv_alindras','Nurelien','paciente','Vine con un informe. La espera es más llevadera cuando sé quién volverá a llamarme.','Elyra puede venir como hija. Los demás podemos venir como pacientes.'),
        ('slv_canal','Aerel','cuidador del canal','La inscripción y el soporte pueden cuidarse por separado si primero acordamos qué tocar.','No toda marca antigua explica por qué el agua se atasca hoy.'),
        ('slv_canal','Fenel','vecina','El desagüe llega a mi patio. Quiero verlo funcionar sin perder la inscripción que dejaron aquí.','Puedo avisar desde abajo mientras inspeccionan arriba.'),
      ],
      'EXT': [
        ('extenia','Asha','comerciante','Mi permiso corresponde a este puesto. Si otra orden lo contradice, que alguien la lea conmigo.','Una caja retenida también es la comida que no vendo.'),
        ('ext_registro','Ova','auxiliar del padrón','Darel firma las copias y yo guardo el recorrido del expediente.','Dejar una duda escrita impide que otro la lea como certeza.'),
        ('ext_boticaria','Ruma','boticaria','Atiendo a vecinos y viajeros. La prisa del distrito militar no cambia las instrucciones de un preparado.','Un uniforme no hace que una herida sea menos dolorosa.'),
        ('ext_boticaria','Sen','paciente','Ulda me arregló la muleta. Nadie le preguntó por su fuerza al comprobar la pieza.','Quiero volver a caminar antes de volver a trabajar.'),
        ('ext_taberna','Bira','tabernera','Héctor suele sentarse al fondo cuando su horario lo permite. Pregunta con calma si lo buscas.','No todos quieren que una llegada se convierta en anuncio.'),
        ('ext_taberna','Ralena','vecina','La posada de Nima conserva una luz cuando alguien tarda en volver.','Ojalá deje de ser necesario que una sola persona espere por todos.'),
        ('ext_muelle','Kor','responsable de carga','Anoto la salida y quién queda a bordo. Una persecución también necesita un rumbo.','Si la tripulación vuelve sin barco, les ofrezco agua antes de hacer preguntas.'),
        ('ext_muelle','Eira','repartidora','Llevo pedidos civiles. Los del palacio siguen otra lista y otra entrada.','Darel puede revisar un recibo sin llevarte al laboratorio.'),
        ('ext_posada','Sena','huésped','Necesito trasladarme mañana. Otra persona necesita quedarse; no podemos pedirle lo mismo a Nima.','Aceptaría una habitación en otra casa si sabemos por dónde llegar.'),
        ('ext_herreria','Turen','aprendiz de Ulda','Ulda corrige mis manos antes de que terminen el movimiento. Quiero aprender sin esconder errores.','Tomé una herramienta sin permiso. Mi vergüenza no la va a devolver sola.'),
        ('ext_templo','Orven','cuidador','Hay atención para caídos en combate. El recinto antiguo sigue otra oportunidad de acceso.','El trabajo de sanar no distingue a una familia por su apellido.'),
        ('ext_templo','Anira','devota','Cuando termina el relevo, la nave principal queda vacía un momento.','No vengo a pedir explicaciones del palacio. Vengo a ayudar con las vendas.'),
        ('ext_camino','Kera','guardia civil','El camino exterior continúa al este. Para el palacio, vuelve a la plaza y sigue al norte.','Revisar un permiso no requiere gritarle a su dueño.'),
        ('ext_camino','Rovel','carretero','No pasaré por una calle a oscuras solo porque parezca más corta.','Puedo llevar equipaje por la ruta segura; las armas las llevan ustedes.'),
        ('ext_palacio_patio','Ilven','ordenanza','Este patio tiene control de entrada. Las reclamaciones civiles van al registro.','Que Torven te haya ayudado no te autoriza a entrar al palacio.'),
        ('ext_palacio_patio','Kalen','carpintero de mantenimiento','Para reparar dentro necesito una autorización concreta. Bram o Thrain conocerán ese oficio si trabajan aquí.','No presto ropa del personal para hacer favores a desconocidos.'),
      ],
      'QAZ': [
        ('qaz_plaza','Nessae','guía de recepción','La oficina está al norte; el muelle, al sur. El camino protegido sale por el este.','Si el traductor no entiende, reformulamos. No repetimos más fuerte.'),
        ('qaz_plaza','Badu','vecino','Los robots patrullan rutas marcadas. El bosque continúa más allá de ellas.','Aquí también nos equivocamos con lo que prometemos a los visitantes.'),
        ('qaz_oficina','Suli','técnica de transcripciones','Guardamos el contexto junto a la frase. Citar una respuesta sin la pregunta cambia mucho.','No poseemos una máquina que convierta cada testimonio en verdad.'),
        ('qaz_boticaria','Kesi','auxiliar sanitaria','Las pruebas del kit se hacen con material de entrenamiento. A los pacientes no los usamos para probar instrucciones.','Si no sé repetir una indicación, la vuelvo a preguntar.'),
        ('qaz_comedor','Makena','cocinera','Denko reúne a la gente; yo dejo la comida al alcance, también de quien no quiere hablar.','Un plato puede esperar cinco minutos sin pedirte una historia.'),
        ('qaz_comedor','Lumo','viajero acogido','Perdí mi cuaderno en el agua. Aún me cuesta explicar qué había dentro.','Me sirve sentarme cerca de alguien, aunque no tenga nada preparado para decir.'),
        ('qaz_muelle','Beni','responsable de acogida','Quien llega del mar se registra aquí y después recibe indicaciones de atención.','Maese Ferro puede contar lo que vivió. No le exijo una versión perfecta al llegar.'),
        ('qaz_muelle','Tavi','operaria de grúa','No retiramos restos mientras alguien pueda necesitar auxilio entre ellos.','Después veremos qué se puede devolver; primero quién ha vuelto.'),
        ('qaz_posada','Sefu','huésped','Denko me preguntó el nombre antes de preguntarme de dónde venía.','Esa noche lo agradecí más que la sopa. Y la sopa era buena.'),
        ('qaz_taller','Zuri','técnica de taller','Probamos una modificación local antes de extenderla. El camino protegido tiene relevo.','Theron puede preguntar lo que quiera; aprender empieza por eso.'),
        ('qaz_taller','Mosi','reparador','Una pieza que solo nosotros podemos cambiar no sirve igual durante un viaje largo.','Temba me pidió una versión que pueda entender sin verme al lado.'),
        ('qaz_memorial','Amali','cuidadora del memorial','Puedes dejar un nombre o guardar silencio. No hacemos de cada pérdida una ceremonia obligatoria.','La atención urgente se organiza aquí cuando alguien del grupo cae.'),
        ('qaz_memorial','Kito','vecino','Acompaño a quien no quiere entrar solo. No hace falta que me cuente a quién recuerda.','Denko me avisará si necesitan una silla más en la mesa.'),
        ('qaz_camino','Nia','operaria de relevo','Asani prueba la ruta; yo mantengo la vigilancia durante la revisión.','El límite de protección está señalado. Al otro lado necesitan su propio equipo.'),
        ('qaz_hangar','Tayo','instructor auxiliar','Las lecciones ocupan siete tardes distintas. Aterrizar también es parte del curso.','Ree puede repetir una explicación. El calendario no se termina repitiendo la misma tarde.'),
        ('qaz_hangar','Nuru','alumna','Kael no necesita un compañero concreto para aprender. Yo también empecé preguntando por cada mando.','Prefiero un aterrizaje correcto a un despegue vistoso.'),
        ('qaz_puesto','Kena','encargada de acogida','Revisamos nombres para devolver a cada persona con su grupo. Estar retenido no significa estar muerto.','Puedes buscar a los dispersos en la costa y a los heridos en la boticaria.'),
        ('qaz_puesto','Sani','mensajero','Llevo noticias entre los tres puntos de rescate. Nadie tiene que desaparecer de la lista para hacer sitio.','Una confirmación corta vale mucho cuando alguien lleva esperando toda la mañana.'),
        ('qaz_boveda3','Yemi','archivista','Esta sala conserva documentos. Podemos explicar su procedencia; no tienes que leerlos todos para pedir ayuda.','Distingo un registro viejo de una respuesta actual.'),
        ('qaz_boveda3','Oba','conservador','Antes de abrir un soporte, reviso cómo se devuelve. Lo frágil también necesita una salida.','No inventaré una fecha para llenar un hueco del archivo.'),
      ],
    }
    for ciudad, filas in fichas.items():
        for nodo,nombre,oficio,frase,segunda in filas:
            pid = 'vec_'+ciudad.lower()+'_'+re.sub(r'[^a-z0-9_]','',nombre.casefold())
            vecino(pid,nombre,nodo,oficio.replace('arrier a','arriera'),frase,segunda,ciudad)
    # Contactos de las tres historias autorales. Identidades nuevas, revisables.
    vecino('arven_rovena','Arven','rov_camino','joven escolta en formación',
        'Corro más rápido que cualquiera. Solo tengo que aprender qué hacer cuando me alcanzan.',
        'Quiero usar estas manos para que algo llegue, no para que desaparezca.','ROV')
    vecino('ilis_rovena','Ilis','rov_boticaria','aprendiz con don de Agua',
        'Estoy practicando sola. No, no hay ningún paciente: solo este cuenco.',
        'Intento curar y el agua se vuelve hielo. A veces me gusta mirarlo, hasta que recuerdo lo que esperan.','ROV')
    vecino('fael_wyndmere','Fael','wyn_taberna','aprendiz de sacerdote',
        'Volveré con Halen mañana. Es una frase que me sale demasiado bien.',
        'No quiero contar lo que pasó allí. Todavía no sé cómo.','WYN')
    # Dos residentes estables por lugar urbano; el canon puede añadir hasta dos.
    for nid, datos in mundo['nodos'].items():
        if datos['region_campana'] in mundo['ciudades'] and not datos.get('salvaje'):
            if len(REPARTO.get(nid,[])) < 2:
                raise ValueError('Falta reparto propio en ' + nid)


def escribir(fuentes=FUENTES):
    PERSONAJES.clear()
    REPARTO.clear()
    ARCOS.clear()
    spec=importlib.util.spec_from_file_location('mundo_guion',ROOT/'game/python-packages/campana_mundo.py')
    modulo=importlib.util.module_from_spec(spec);spec.loader.exec_module(modulo)
    mundo=modulo.construir_mundo()
    poblacion(fuentes,mundo)
    escribir_arcos()
    originales=json.loads((fuentes/'revision_v2/arcos_v2.json').read_text())
    por_id={a['id']:a for a in originales}
    assert set(ARCOS)==set(por_id), (set(por_id)-set(ARCOS))
    for mid, arco_datos in ARCOS.items():
        original=por_id[mid]
        arco_datos.update(id=mid, titulo=original['titulo'], ciudad=mid[:3],
            prosa=original['conflicto'], cierre=original['cierre'],
            fuente='misiones/'+mid+'.md', version_propuesta=2,
            experiencia=160 if mid[-2:] in ('01','02','03','04') else 240,
            oro=4 if mid[-2:] in ('01','02','03','04') else 7)
    resultado=dict(version=1,personajes=PERSONAJES,reparto=REPARTO,arcos=ARCOS,
        fuentes=dict(arcos_sha256=hashlib.sha256((fuentes/'revision_v2/arcos_v2.json').read_bytes()).hexdigest(),
        paquete=fuentes.name), excepciones=['Aldenbrock: elenco reducido del autor',
        'Base sectaria y palacio: encuentros hostiles/cautivos, sin residentes genéricos',
        'Nodos salvajes: fauna y contactos de misión; sin cuota urbana'])
    perfiles = ROOT/'tools/historias_ciudades/nombres_regionales.json'
    if perfiles.is_file():
        resultado = aplicar_nombres_regionales(resultado, json.loads(perfiles.read_text()))
    salida=ROOT/'game/data/historias_postdemo.json'
    salida.write_text(json.dumps(resultado,ensure_ascii=False,indent=2)+'\n')
    print(len(PERSONAJES),'personajes provisionales;',len(REPARTO),'lugares;',len(ARCOS),'arcos V2.')


def escribir_arcos():
    """Diálogos nuevos adaptados de las 42 fichas leídas, para revisión autoral."""
    historias_ballenar()
    historias_rovena()
    historias_wyndmere()
    historias_lumensia()
    historias_slevferia()
    historias_extenia()
    historias_quazelia()


def historias_ballenar():
    arco('BAL-01','vico_ballenar,leda_ballenar',
      ['muelle_ballenar','playa_ballenar','bal_senales','muelle_ballenar'],[
      '''F|Por aquí, hacia la entrada. El farol amarillo queda a tu... espera, esa es una pared.
S|Repite desde el principio. La pared no necesita entrar al puerto.
_|Vico se ríe tarde. Una barca llega detrás de él con un costado golpeado.''',
      '''F|Desde esta piedra se ven los dos faroles. El nuevo y el que debía apagar.
p|Entonces podían seguir cualquiera de los dos.
F|Y yo seguía diciendo que la señal estaba clara. Apartémonos del agua antes de comprobar la otra marca.''',
      '''F|Si tú llevas el aviso, puedo cambiar esto antes de que Leda venga.
p|¿Y qué hará el siguiente vigía cuando encuentre lo mismo?
F|Confiará en mí. Ese es el problema.''',
      '''F|Dejé los dos encendidos. El cambio era mío y no lo anoté.
S|Hoy haces la prueba conmigo. Mañana también habrá alguien que la compruebe.
F|Voy a escribir quién hizo cada cambio. Incluido este.'''],[
      ('ensayo','Ayudar a Vico a ensayar lo que dirá','p|Dilo como acabas de decirlo. Podemos practicar aquí.\nF|Bien. Sin empezar por una excusa.'),
      ('acompanar','Acompañarlo y dejarle la palabra','p|Voy contigo. La explicación es tuya.\nF|Entonces no me escondas detrás de ti cuando lleguemos.')],
      encuentro={'ids':['cangrejo_colosal'],'opcional':True},etapa_encuentro=1,
      revisita='F|Nuban comprobó mi señal. Encontró una cuerda floja antes que yo. Esta vez se lo agradecí.')
    arco('BAL-02','amaro_ballenar,vec_bal_neris',
      ['bal_boticaria','bal_boticaria','muelle_ballenar','bal_boticaria'],[
      '''F|[player_name], ¿verdad? La última vez preguntaste antes de entrar. Me acordé.
_|Amaro llama también por su nombre a quien espera junto a la puerta.
F|Hay una receta que todavía no debo entregar. Necesito que Neris la vea.''',
      '''F|Copié esta abreviatura de otra ficha. No sé si aquí significa lo mismo.
S|Falta información. Hiciste bien en apartarla; lo revisamos antes de hablar de tratamientos.
F|Creí que reconocer un nombre me daba derecho a reconocer lo demás.''',
      '''vec_bal_eume|La esquina rota tapaba tu nombre. La carta del relevo volvió al muelle.
F|La esperaba desde ayer. Debí preguntar en vez de llenar el turno con lo que no sabía.
p|Podemos llevarla juntos. Neris tiene que saber cuándo llegará la ayuda.''',
      '''F|Puedo ordenar la fila y acompañar la espera. Para esta consulta necesito a Neris.
S|Y yo necesito que sigas aquí. Hoy nadie tiene que atenderlo todo.
F|Entonces mañana volveré a saludarte por tu nombre. Con eso puedo empezar.'''],[
      ('paciente','Acompañar primero la explicación al paciente','F|Voy a explicarle por qué no entregué la receta. Después organizamos el relevo.'),
      ('relevo','Acordar el relevo y después hablar con el paciente','S|Dejemos cubierto el puesto. Amaro, tú puedes explicar la espera cuando terminemos.')],decision=3,
      revisita='F|[player_name]. Sí, lo recuerdo. Y ahora también recuerdo qué preguntas debo llevarle a Neris.')
    arco('BAL-03','tessa_ballenar,vec_bal_otil',
      ['mercado_ballenar','mercado_ballenar','bal_senales','mercado_ballenar'],[
      '''F|Ese pescado no es de la especie que te cobran. Tiene otra cola.
p|Yo estaba mirando los ojos.
_|Tessa paga unas monedas que faltaban en la entrega de Otil. Él no parece sorprendido.''',
      '''S|En el lote pequeño pierdo poco. En el grande, la misma diferencia paga la cena de una semana.
F|La pesa está mal. Llevo meses completando lo que falta para no perder al proveedor.
p|¿Puedes seguir haciéndolo?
F|No. Y ahora voy a tener que decirlo delante de él.''',
      '''F|Guardamos la pesa de referencia junto al puesto. Esta no depende de sus cuentas.
p|¿Quieres que te acompañe a hablar?
F|Sí. Quiero que escuchen la medida, aunque yo tenga miedo al decirla.''',
      '''F|Estos son los lotes comprobados. Pido corregirlos y pesar las próximas ventas delante de todos.
S|Puedo mostrar mis recibos. No necesito que el proveedor me tenga cariño.
_|Tessa coloca ambas pesas a la vista. El acuerdo queda junto a la balanza.'''],[
      ('reunion','Empezar con una reunión de los afectados','F|Primero los recibos de quienes perdieron. Después lo contamos al resto.'),
      ('publico','Presentar la prueba en la mesa pública del mercado','F|Iré con Otil. No voy a convertir una medida en una amenaza.')],
      revisita='F|Hoy rechazó una entrega antes de pesarla. Otil esperó. No nos quedamos sin pescado por decir que no.')
    arco('BAL-04','coral,vec_bal_leris',
      ['taberna_ballenar','bal_registro','muelle_ballenar','taberna_ballenar'],[
      '''F|Aparté el asiento que no cojea. Me debías una visita, no una explicación.
S|Dijeron que vuelven algunas personas desaparecidas. ¿La mesa es por eso?
_|Coral mira los platos que ya ha puesto y tarda en responder.''',
      '''vec_bal_bela|El aviso menciona una embarcación. Los nombres se añadieron después, de boca en boca.
F|Yo repetí uno como si lo hubiera leído aquí.
S|Entonces todavía no sabemos si mi hermana viene.''',
      '''F|Van a entrar esperando verla. ¿Cómo les digo que no lo sé?
p|Antes de que empiece la cena. Puedes estar con ellos sin prometer un regreso.
F|La mesa sigue puesta. Pero les contaré lo que comprobamos, no lo que quisiera servirles.''',
      '''F|No tenemos nombres confirmados. Si llegan noticias, volveré al registro con ustedes.
S|Hoy puedo sentarme. Mañana no me preguntes todavía si estoy mejor.
F|Mañana te preguntaré si prefieres sopa o pan.'''],[
      ('juntos','Explicar lo confirmado a toda la mesa','F|Esperaré a que se sienten y lo diré antes de repartir.'),
      ('primero','Hablar primero con quienes esperan a alguien concreto','F|Sí. Leris no debería enterarse mientras los demás la miran.')],
      revisita='F|Ya no preparo un lugar para una noticia. Lo preparo para quien venga a comer.')
    arco('BAL-05','miro,vec_bal_isen',
      ['taberna_ballenar','playa_ballenar','playa_ballenar','taberna_ballenar'],[
      '''F|Tenía una boca que podía tragarse el muelle. El muelle pequeño, naturalmente.
p|¿Y la red que falta?
F|Esa parte sí la vi. ¿Vendrías conmigo sin reírte hasta que lleguemos?''',
      '''F|Estas marcas son suyas. Lo de los tres pares de ojos... eso me lo imaginé en la oscuridad.
S|Algo arrastró la red. Nos basta con eso para revisar el paso.
p|Cuéntame solo por dónde pudiste volver.''',
      '''F|Es más pequeña. No por eso quiero acercarle la mano.
_|Una criatura costera se mueve entre los restos de la red. La retirada sigue abierta.
S|Podemos despejar ahora o marcar el lote para recogerlo con la marea baja.''',
      '''F|La vi. Me asusté. Sujeté una cuerda mientras volvíamos. Creo que esa es la historia entera.
p|Esta vez tiene tu parte.
F|Y cabe en menos de una jarra. Eso va a disgustar al tabernero.'''],[
      ('combatir','Combatir para sacar el lote ahora','F|Sujetaré la cuerda desde aquí. Esa parte sí sé hacerla.'),
      ('marea','Marcarlo y organizar una recogida segura','S|Dejo señal y horario para la recogida. Nadie baja sin comprobar la marea.')],
      encuentro={'ids':['tortuga_arrecife'],'solo_opcion':'combatir'},
      revisita='F|Hoy conté que me temblaban las manos. Se rieron conmigo, no antes de escuchar.')
    arco('BAL-06','predicadora,vec_bal_leris',
      ['mercado_ballenar','taberna_ballenar','muelle_ballenar','mercado_ballenar'],[
      '''F|Guardar el atril cuesta más que hablar desde él. ¿Me sostienes esta esquina?
p|Prometiste un traslado para quienes esperan ayuda. ¿Quién lo organiza?
F|Tengo el aviso. Pensé que eso bastaba para recomendarlo.''',
      '''S|Pregunté por mi hermana. Me dijeron que esperara una convocatoria, pero nadie me dio un nombre.
F|¿Quieres venir cuando preguntemos en el muelle?
S|Sí. Pero no lleven mi historia como ejemplo en el próximo sermón.''',
      '''leda_ballenar|No tenemos ese destino registrado. Tampoco una persona a quien entregarles la carga.
F|Les ofrecí confianza con un folleto que no sé comprobar.
p|Puedes retirar esa recomendación sin pedirles que abandonen todo lo demás.''',
      '''F|Este traslado no está confirmado. No voy a seguir recomendándolo mientras nadie responda.
S|Quiero oírte decirlo también a quien estuvo ayer.
F|Lo haré. Después podemos contrastar las próximas convocatorias juntas.'''],[
      ('privado','Hablar con ella en privado y acompañar la rectificación','F|Primero ordenaré lo que sé. La rectificación la haré yo.'),
      ('publico','Pedir la rectificación ante quienes oyeron la promesa','F|Estarán enfadados. Tienen derecho a preguntar por lo que les dije.')],
      revisita='F|Ahora pregunto por el contacto antes de repartir un aviso. Hay reuniones que siguen sin responder.')


def historias_rovena():
    arco('ROV-01','maura_rovena,gisel_rovena',
      ['rov_herreria','rov_registro','rov_exterior','rov_herreria'],[
      '''F|Esta taza aguanta... bueno, ahora aguanta menos. Era una prueba.
_|Maura aparta una caja con otras piezas iguales bajo la mesa.
F|No mires esa. Todavía no había decidido qué hacer con ella.''',
      '''S|Traje este recipiente de vuelta. Pierde por debajo; no lo usamos con preparados.
F|El lote salió del mismo barro. Una pintura bonita no va a cerrar la grieta.
p|Podemos comprobarlos antes de que se entregue el resto.''',
      '''F|Aquí recogía arcilla cuando aprendía. Antes rompía piezas sin esconderlas tan deprisa.
p|Podemos marcar las que sirven para otro uso.
F|Sí. Pero primero voy a sacar de circulación las que prometí para atención.''',
      '''F|Estas serán macetas, con la grieta marcada. Los recipientes médicos tendrán reemplazo comprobado.
S|Así puedo explicar el cambio a quien los recibe.
F|Y esta pieza nueva se queda sin pintar hasta que sepamos si funciona.'''],[
      ('rehacer','Retirar el lote y acordar una nueva entrega','F|Anotaré lo que falta. Prefiero una fecha honesta a otro frasco inseguro.'),
      ('separar','Separar usos seguros y reemplazar los recipientes de atención','F|Las macetas irán aparte. Nadie tendrá que adivinar para qué sirve cada pieza.')],
      encuentro={'ids':['garza_lancera'],'opcional':True},
      revisita='F|Dejé una taza rota a la vista para enseñar la grieta. Hoy alguien preguntó antes de comprar.')
    arco('ROV-02','gisel_rovena,vec_rov_ada',
      ['rov_registro','rov_registro','rov_embarcadero','rov_registro'],[
      '''F|El turno de Yara está cubierto y el de la mensajera también. ¿Por qué llevo abrigo?
S|Porque ibas a salir. Mi turno empieza en cuanto me dejes esa lista.
F|Ah. Había organizado hasta olvidarme de la única persona que tenía libre.''',
      '''F|Esta pregunta podría llegar cuando no esté. Y esta otra también.
S|Entonces las anoto y pregunto a quien corresponde. No necesito que no exista ninguna pregunta.
p|Pueden acordar cuáles sí requieren llamarte.''',
      '''F|Aquí huele a cuerda mojada. Había olvidado que el puerto no es solo el final de mis recados.
p|La lista quedó con Ada.
F|Ya sé. Me gustaría pasar cinco minutos sin nombrarla.''',
      '''S|Cambié el orden de dos entregas. Las dos llegaron; aquí está el motivo.
F|No es como lo habría hecho yo.
_|Gisel toca el lápiz, lo deja sobre la mesa y cuelga el abrigo para la próxima salida.'''],[
      ('escuchar','Caminar y dejar que Gisel elija de qué hablar','F|Gracias. Voy a señalarte el barco que me gusta sin convertirlo en tarea.'),
      ('preguntar','Preguntar qué quiere conservar fuera del trabajo','F|Me gustaría volver aquí aunque no tenga una carta que entregar.')],
      revisita='F|Ada cubre una tarde. Todavía miro la lista al volver; ahora intento hacerlo después de saludarla.')
    arco('ROV-03','rema_rovena,vec_rov_taris',
      ['rov_tejidos','rov_registro','rov_salida_trasera','rov_tejidos'],[
      '''F|La manga queda como nueva. No cobro esta vez; la costura se abrió donde la había remendado yo.
p|¿Conoces las prendas de las reuniones?
_|Rema dobla el dibujo por la mitad antes de contestar.''',
      '''F|Esa costura es mía. Preparaba pedidos sin preguntar adónde iban.
p|¿Qué puedes comprobar ahora?
F|Un cuaderno con las entregas. Lo dejé en el almacén al abandonar esos trabajos.''',
      '''S|Puedo abrir el paso de atrás. Primero vemos si queda alguien dentro.
F|No quiero que mi ayuda borre lo que hice. Quiero entregar lo que todavía puedo comprobar.
p|Entonces salimos con el cuaderno y hablamos con el registro.''',
      '''F|Estos son los pedidos que hice. No conozco toda la organización y no voy a inventarla para parecer útil.
_|Rema deja el cuaderno con las entregas verificables y ofrece ajustar las prendas recuperadas.
F|También preguntaré qué hace falta para quienes volvieron.'''],[
      ('juntos','Acompañarla a declarar con el cuaderno','F|Voy contigo. Si me trabo, déjame terminar antes de responder por mí.'),
      ('datos','Presentar los registros y darle espacio para responder','F|Responderé por esas entregas. Las dudas que queden también deben estar escritas.')],
      encuentro={'ids':['sectario_sombra'],'opcional':True},
      revisita='F|Puse los destinatarios a la vista antes de aceptar otro encargo. Esta vez sí pregunté para quién era.')
    arco('ROV-04','ralf,wren',
      ['rov_casa_wren','rov_embarcadero','rov_embarcadero','rov_casa_wren'],[
      '''F|Ya había elegido: quiero mirar barcos. Ustedes llevaban rato eligiendo por mí.
S|Entonces planeamos las paradas y cómo volvemos si te cansas.
F|Eso sí. Pero el barco quiero escogerlo yo.''',
      '''eldan_rovena|Podemos sentarnos cerca del embarcadero. No hace falta subir para ver las salidas.
S|¿Hay un lugar tranquilo para descansar a mitad del camino?
F|Pregunten eso. No pregunten si soy capaz de querer salir.''',
      '''F|Ese parece torcido. Seguro que desde arriba no se ve igual.
_|Ralf dibuja una proa más grande que el resto del barco. Al terminar pide sentarse.
S|¿Quieres volver después del descanso?
F|Sí. Ya tengo lo que quería mirar.''',
      '''F|Dejé sitio para otra vela. Puedo acabarla la próxima vez.
S|La próxima salida la hablamos juntos. Hoy me alegra haber estado contigo.
_|Ralf guarda el dibujo sin que nadie lo convierta en una prueba de salud.'''],[
      ('muelle','Preparar el paseo que Ralf eligió, con paradas','F|El muelle. La feria puede esperar otra tarde.'),
      ('vista','Proponer la zona de vista tranquila y preguntarle','F|Desde allí veo salir los barcos. Esa también me sirve.')],decision=1,
      condiciones=['wren_disponible','ralf_rovena'],
      revisita='F|Hoy le dibujé la segunda vela. No es más rápido por tener dos, ¿o sí?')
    arco('ROV-05','eldan_rovena,vec_rov_irsa',
      ['rov_embarcadero','rov_registro','rov_embarcadero','rov_embarcadero'],[
      '''F|Un pasajero puntual cabe en cualquier barco. Uno tarde suele traer tres explicaciones.
S|Yo estaba aquí antes de la hora. La hora de ayer.
_|Eldan mira a la pasajera que había dejado esperando mientras hablaba.''',
      '''S|El aviso estaba dentro. Vengo andando desde el lado de la costa.
F|Mis clientes lo supieron al recoger su carga. Supuse que los demás también.
p|El anuncio no recorrió el mismo camino que ella.''',
      '''F|Puedo reprogramar parte de la carga y hacer una conexión segura.
S|Necesito saber cuándo y dónde. No que me regales un favor que deba agradecer después.
F|Entonces lo acordamos como parte del servicio.''',
      '''F|Horario fuera de la oficina, punto de espera y contacto si cambia. Irsa, dime si falta algo.
S|Una letra que pueda leerse sin llegar a la puerta.
F|Eso también. Voy por la tablilla grande.'''],[
      ('conexion','Negociar una conexión local sin pagar','F|Reprogramaré la carga. Podemos resolverlo sin cobrarte mi error.'),
      ('acompanar','Acompañar a Irsa hasta el cruce acordado','S|Me sirve. Así la primera vez no vuelvo a buscar un horario que nadie puso fuera.')],
      revisita='F|Irsa pasó hoy sin preguntarme la hora. Leyó el aviso desde el camino; funcionó.')
    arco('ROV-06','gisel_rovena,eldan_rovena',
      ['rov_registro','rov_salida_trasera','rov_salida_trasera','rov_registro'],[
      '''F|No voy a retirar las llaves. Lo pensé, pero primero quiero saber qué pasó.
S|Yo cerré ayer. O creí cerrar: la barra no encajó.
p|Revisemos la puerta antes de decidir que nadie volverá a usarla.''',
      '''S|La huella entra por debajo de la carga. Dejé espacio entre la barra y la piedra.
F|Taris puede abrir la salida. Yo ayudaré a mover estas cajas.
_|Una criatura golpea una tabla desde el interior del almacén.''',
      '''S|La salida está despejada. Podemos atraerla hacia la costa o proteger a quienes retiran las cajas.
F|Yo no entraré a pelear. Puedo mantener libre este lado.
p|Haremos una cosa cada vez.''',
      '''S|Cerramos juntos y dejamos la comprobación anotada.
F|La llave sigue compartida. Si falla algo, quiero enterarme antes de cambiar otra vez todas las reglas.
_|Gisel guarda su copia y deja la otra en la mano de Eldan.'''],[
      ('desviar','Guiar a la criatura a la salida despejada','S|Haré ruido desde la zona segura. Que nadie se quede junto a la puerta.'),
      ('combatir','Combatir mientras retiran la carga','F|Moveremos las cajas detrás de ti. La salida seguirá abierta.')],
      requiere=['ROV-02'],encuentro={'ids':['garza_lancera'],'solo_opcion':'combatir'},
      revisita='F|La llave está donde acordamos. Ayer Eldan avisó de una tabla floja y la revisamos antes de cerrar.')


def historias_wyndmere():
    arco('WYN-01','nela_wyndmere,vec_wyn_tala',
      ['bahia_wyndmere','wyn_rompeolas','wyn_exterior','bahia_wyndmere'],[
      '''F|Si vas mirando ese plano, acabarás mojando el papel antes que los pies.
p|Esta caja tiene la marca de una familia. ¿La reconoces?
F|Sí. Dime exactamente por qué lado llegaste. Mi plano los mandaba por otro.''',
      '''S|El paso bajo cambió. Quien vino siguió la marca vieja que copié de Nela.
F|Yo dije que seguía siendo seguro sin volver a comprobarlo.
p|Podemos corregir la ruta y explicar el cambio.''',
      '''F|Esa piedra es un punto de regreso. La siguiente se cubre antes; la rodeamos.
p|Estás cambiando la instrucción.
F|Ahora estoy mirando el camino. Tendría que haber empezado por ahí.''',
      '''F|Devolvemos la caja sin abrirla. Esta ruta lleva fecha y marca la vuelta.
S|Avisaré a quienes copiaron el plano anterior.
F|Yo también. Que escuchen de mí por qué lo cambié.'''],[
      ('plaza','Acordar una recogida de pertenencias en la plaza','F|Pondré el aviso sin exponer lo que hay dentro de cada caja.'),
      ('entregas','Acompañar las devoluciones a sus dueños','F|Podré explicar la ruta a cada persona. Gracias por venir.')],
      encuentro={'ids':['leon_marino_escarcha'],'opcional':True},
      revisita='F|Corregí una marca esta mañana. Ya no espero a que otro se moje para decidir que cambió.')
    arco('WYN-02','dima_wyndmere,bruna_wyndmere',
      ['wyn_varadero','wyn_herreria','wyn_varadero','wyn_herreria'],[
      '''F|El nudo está bien. He comprobado los dos extremos.
S|Te falta comprobar a quién dejaste sosteniéndolos.
_|Bruna coloca un arnés al lado de Dima. Él había preparado la salida solo.''',
      '''F|Si tiro dos veces, aflojas. Si tiro una, esperas. Lo expliqué al revés antes.
p|Repetimos aquí, con los pies en seco.
S|Ese ensayo es parte del trabajo. No una vergüenza que haya que saltarse.''',
      '''F|Veo parte del lote. La corriente tapa el resto. Podemos sacar lo seguro y volver con más apoyo.
_|Un movimiento junto a las redes anuncia fauna marina antes de que Dima baje.
p|Primero elegimos el alcance de la salida.''',
      '''F|Bruna comprobó el arnés. Ravel mantuvo la cuerda. Yo indiqué la maniobra.
S|Bien. Mañana le enseñas a otro ese nudo.
F|Puedo enseñarlo sin decir que con eso ya sabrá hacerlo todo.'''],[
      ('seguro','Recuperar solo lo accesible y registrar lo pendiente','F|Volveré con condiciones mejores. Hoy nadie tiene que demostrar cuánto aguanta.'),
      ('equipo','Organizar apoyo para proteger la maniobra','S|Ravel releva la cuerda. El grupo despeja el paso y se detiene si cambia la corriente.')],
      encuentro={'ids':['anguila_farol'],'solo_opcion':'equipo'},
      revisita='F|Salimos de dos en dos. Todavía me cuesta pedirlo; ya no me cuesta decidir que hace falta.')
    arco('WYN-03','soren_wyndmere,nela_wyndmere',
      ['wyn_registro','wyn_rompeolas','wyn_registro','bahia_wyndmere'],[
      '''F|Recuerdo todas las velas. Azules, blancas... ¿La hora? La hora está aquí.
_|Soren cubre otra anotación con la mano.
p|¿La luz que mencionaste la viste tú?
F|La luz sí. Lo que hacía allí la gente, no.''',
      '''vec_wyn_tala|Fue el relevo del rompeolas. Llevábamos una lámpara nueva al puesto.
F|Yo dije que habían desembarcado sin avisar.
S|Una observación y una acusación no ocupan la misma línea.''',
      '''F|Marco lo que vi y dejo esta columna para comprobarlo. La segunda entrada sigue sin contacto registrado.
S|Esa se puede contrastar. No necesitamos que inventes quién iba a bordo.
p|La pista seguirá siendo útil si dices hasta dónde llega.''',
      '''F|Acusé al relevo por una luz que no comprobé. He corregido mi registro.
_|Soren devuelve a Tala su nombre limpio y conserva una entrada limitada para investigar.
F|¿Puedo preguntarte por la hora del siguiente turno?'''],[
      ('plaza','Rectificar ante quienes escucharon en la plaza','F|Iré con Tala y explicaré qué vi. Y qué añadí yo.'),
      ('vecinos','Visitar a quienes repitieron el rumor','F|No voy a mandarles una corrección que no sepan de quién salió.')],
      revisita='F|Hoy no reconocí una vela. Pregunté. No me quitaron la libreta por eso.')
    arco('WYN-04','sable,orin',
      ['wyn_casa_orin','wyn_varadero','wyn_casa_orin','wyn_casa_orin'],[
      '''S|Hoy la invitación es a cenar. No hay red que arreglar antes.
F|Entonces no sabré dónde poner las manos.
S|En la mesa, para empezar.''',
      '''F|Podría llevar una cesta y sentir que vine por algo concreto.
p|La cesta estaba pedida. No tienes que añadirle una tarea nueva.
F|Lo sé. Me lo tendrás que recordar mientras volvemos.''',
      '''S|Sigues apartando los platos antes de que terminemos.
F|Antes ayudaba así.
S|Antes eras más pequeña. También comías despacio cuando querías quedarte.
_|Sable deja un plato donde estaba y se sienta otra vez.''',
      '''F|Hoy me quedaré un rato. Otro día avisaré antes de venir.
S|Con eso basta. No tienes que recuperar todos los días de una sola vez.
_|La mesa conserva una conversación que no necesitan terminar esta noche.'''],[
      ('mesa','Compartir la cena si Sable quiere','F|Quédate. Si Orin empieza a contar algo terrible, al menos tendrás una versión de mí que no controlo.'),
      ('privacidad','Ayudar a preparar y darles privacidad','F|Gracias. No hace falta que salgas deprisa; todavía quiero que pruebes esto.')],
      condiciones=['sable_familia'],
      revisita='F|Orin preguntó cuándo vuelvo. Esta vez le respondí con una tarde, no con una excusa.')
    arco('WYN-05','soren_wyndmere,bruna_wyndmere',
      ['wyn_registro','wyn_herreria','wyn_varadero','wyn_registro'],[
      '''F|Ya firmo los pedidos. Esta es mi letra de persona responsable.
S|¿Y esta otra firma sobre la misma sal?
_|Soren aparta el segundo encargo sin encontrar dónde esconderlo.''',
      '''F|Prometí el lote dos veces. Pensé que llegaría otra entrega antes de que se notara.
S|Los dos clientes contaban con él. Vamos a preguntar qué plazo pueden aceptar.
p|No hace falta arreglarlo pagando a escondidas.''',
      '''F|Uno puede esperar si recibe una parte ahora. El otro necesita confirmar su viaje.
S|El lote vecino no es nuestro por tener prisa. Si no acordamos parte, reprogramamos.
F|Voy a hablar antes de firmar otra cantidad.''',
      '''F|Cumplí esta entrega. Aquí sigue escrito lo que debo y cuándo puedo comprobarlo.
S|Esa letra me gusta más.
F|Es la misma. Tuve que hacer sitio para la fecha de revisión.'''],[
      ('fechas','Reprogramar con el acuerdo de ambos compradores','F|Haré dos avisos distintos. No volveré a esconder una promesa debajo de la otra.'),
      ('parte','Negociar una entrega parcial que el vecino pueda ofrecer','S|Preguntamos por la cantidad disponible. Si no alcanza, dejamos la fecha pendiente a la vista.')],
      requiere=['WYN-03'],
      revisita='F|Hoy dejé un espacio sin firmar hasta consultar la entrega. La pluma sobrevivió a la espera.')
    arco('WYN-06','dima_wyndmere,nela_wyndmere',
      ['wyn_herreria','wyn_rompeolas','wyn_exterior','wyn_varadero'],[
      '''bruna_wyndmere|Ravel avisó que el agua cerró el paso bajo. Está en un descanso alto.
F|Conoce nuestras señales. Necesitamos preparar la vuelta antes de acercarnos.
S|Traigo el plano corregido, y aun así revisaré la entrada.''',
      '''S|Aquí queda el punto de regreso. Si este paso cambia, usamos la salida alta que acabamos de comprobar.
F|Ravel nos oye desde arriba. Voy a pedirle que espere donde está.
p|La maniobra tendrá ayuda; nadie baja solo.''',
      '''vec_wyn_ravel|Veo su cuerda. Dima, esta vez dime tú cuándo moverme.
F|Esperas mi señal. El grupo despejará el paso y Nela vigilará la vuelta.
_|Hay fauna entre el descanso y la costa; la otra salida ha quedado preparada.''',
      '''vec_wyn_ravel|No quiero volver a oír esa tabla crujiendo. Gracias por no improvisar la salida.
F|Yo también esperé una señal. No lo habría hecho hace unos viajes.
bruna_wyndmere|Entonces guardamos el plan. Y revisamos el torno antes de mañana.'''],[
      ('regreso','Usar la vuelta comprobada y proteger el paso','F|Seguimos el punto de regreso. Solo entramos cuando el grupo despeje la amenaza.'),
      ('alta','Evacuar por la salida alta preparada','S|Confirmaré cada descanso. Es más largo; hoy eso nos sirve.')],
      requiere=['WYN-01','WYN-02'],encuentro={'ids':['nautilo_baluarte'],'solo_opcion':'regreso'},
      revisita='F|Ravel volvió a trabajar con relevo. Si cuenta que lo sacamos de allí, incluye quién preparó la vuelta.')


def historias_lumensia():
    arco('LUM-01','osa_lumensia,vec_lum_iver',
      ['lum_archivo','lumenia','lum_camino','lum_archivo'],[
      '''F|Esta ventana tenía una moldura preciosa. ¿Buscas llegar a la casa o recordar cómo era?
S|Buscaba entregar una carta. La casa ya no está.
_|Osa mira el plano que acaba de ofrecerle.''',
      '''F|Aquí girábamos cuando yo era pequeña. La puerta nueva está dos pasos más allá.
S|Mi carta necesita una dirección de hoy.
F|Y yo dibujé un recuerdo como si aún pudieras entrar en él.''',
      '''F|Desde este borde se ve el acceso que sigue abierto. Lo recorreremos antes de dibujarlo.
p|Puedes conservar la ventana en otra copia.
F|Eso quiero. Pero esta ruta tiene que servirle primero a quien va andando.''',
      '''F|Este es el plano de uso. Este otro conserva las casas que recuerdo.
S|Ahora sé cuál seguir. ¿Puedo mirar después la ventana?
F|Claro. Esa vez te contaré qué estoy dibujando.'''],[
      ('capa','Conservar los recuerdos en una capa identificada','F|La marca dirá que es historia. No otra puerta que alguien tenga que buscar.'),
      ('archivo','Guardar una copia histórica separada','F|Dos planos, con dos usos escritos. Puedo querer los dos.')],
      revisita='F|Hoy alguien llegó donde quería. Después me preguntó por la ventana; me alegró poder contar ambas cosas.')
    arco('LUM-02','celin_lumensia,vec_lum_uren',
      ['lum_taberna','lum_taberna','lum_herreria','lum_taberna'],[
      '''F|Una canción rápida, pero tranquila. Alegre, salvo el final. Puedo intentar esas tres peticiones a la vez.
p|El fragmento que tocaste antes era distinto.
F|Ese todavía no termina. Siempre encuentro algo que reparar antes.''',
      '''F|Justo aquí me falla la cuerda.
p|La cuerda sonó bien en la otra canción.
F|Sí. Supongo que lo que falla no suena. No sé si quiero que escuchen lo que sigue.''',
      '''vec_lum_darelien|La clavija común sirve. Pruébala antes de marcharte.
F|Ya no tengo una pieza pendiente que usar de excusa.
p|Puedes terminar ante poca gente. Nadie te pidió que empieces perfecto.''',
      '''_|Celin repite un compás que salió torcido y llega al final sin cambiar de canción.
S|¿La anotamos para otra noche?
F|Sí. La canción no termina peor porque termine.'''],[
      ('pequeno','Proponer un ensayo ante la mesa pequeña','F|Me sirve. Quiero escucharla completa antes de intentar llenar el salón.'),
      ('anunciado','Acordar una presentación que Celin quiera anunciar','F|Pondré yo el aviso. Y pondré que es nueva; no una promesa de que saldrá igual que las otras.')],
      revisita='F|La terminé otra vez. Sigue habiendo un compás que me cuesta; esta vez lo practiqué sin esconder la canción.')
    arco('LUM-03','eiran_lumensia,vec_lum_sela',
      ['lum_jardin','lum_jardin','lum_camino','lum_jardin'],[
      '''F|Esa maceta no está vacía. Tiene algo que todavía no ha querido enseñarte.
S|Mi fila tampoco estaba mal. La moviste en cuanto me fui.
_|Eiran guarda la regadera detrás de su espalda como si lo delatara.''',
      '''F|La distancia era distinta. No expliqué cuál esperaba.
S|Podías preguntarme por qué la dejé así. No sabía que ayudar significaba adivinarte.
p|Prueben una parcela cuyo acuerdo conozcan los dos.''',
      '''F|Voy a dejar que Sela prepare el borde mientras recogemos semillas comunes.
p|Podemos volver al terminar, sin comprobar cada paso desde aquí.
F|Todavía iba a decirte que anduviéramos más deprisa.''',
      '''S|La fila recibe agua. Cambié el borde para no pisarla al entrar.
F|Veo por qué. Se queda.
_|Eiran deja la regadera donde la próxima persona pueda encontrarla.'''],[
      ('parcelas','Acordar parcelas y usos compartidos','F|Tendremos espacio para probar sin rehacer lo del otro por costumbre.'),
      ('turnos','Preparar turnos con pocas instrucciones claras','S|Si algo necesita cambiar, lo dejamos avisado. No se muda a escondidas.')],
      revisita='F|Ayer regó otra persona. Hoy pude sentarme a mirar en vez de salir a corregirla.')
    arco('LUM-04','vela_lumensia,vec_lum_risel',
      ['lum_posada','lum_posada','lumenia','lum_posada'],[
      '''F|Tu bebida va sin esa hoja, ¿verdad? Me acordé de cómo la apartaste.
S|Vela, otra persona tiene mi llave.
_|Vela comprueba dos reservas que había aceptado para la misma habitación.''',
      '''F|Puedo darles mi cuarto y quedarme en el banco.
p|¿Eso resuelve lo que acordaste con ellos o te evita decirles que te equivocaste?
F|Las dos cosas se parecen demasiado cuando estoy cansada.''',
      '''S|Aceptaría otra casa si sabemos cómo llegar y si quien recibe está de acuerdo.
F|Voy a preguntarlo. También podemos compartir solo si los dos lo quieren.
p|La respuesta será de los huéspedes, no de la lista de reservas.''',
      '''F|Esto sí puedo ofrecer hoy. Y esto queda confirmado con quien los recibe.
S|Gracias por explicarlo antes de llevar nuestras cosas.
F|Mañana diré que una habitación está ocupada. La bienvenida no tiene que contener otra cama imaginaria.'''],[
      ('traslado','Acordar un traslado voluntario a otra casa','F|Lo comprobamos con las dos personas antes de mover una maleta.'),
      ('compartir','Consultar una estancia compartida y respetar la respuesta','S|Podemos aceptarlo con condiciones. Si uno no quiere, usamos la otra casa.')],
      revisita='F|Hoy dije que no había sitio. Pude ayudar a encontrar otro sin entregar mi cama como castigo.')
    arco('LUM-05','osa_lumensia,vec_lum_iriael',
      ['lum_archivo','lum_cementerio','lum_archivo','lum_cementerio'],[
      '''F|Estas copias no coinciden. Antes habría escogido la más antigua; ahora veo que ninguna me dice quién preguntó.
p|¿Quién puede reconocer el nombre?
F|Iriael tiene un documento familiar. Le pediremos permiso para verlo.''',
      '''S|Puedo mostrar esta página. No quiero explicar toda su vida junto a la tumba.
F|Con el nombre y lo que quieras compartir basta.
_|Osa no empieza a dibujar mientras Iriael decide qué parte del documento enseñar.''',
      '''F|La referencia confirma el nombre. No confirma la historia que alguien añadió después.
p|Deja esa diferencia en la nota.
F|Y dejaré que Iriael decida qué desea hacer público.''',
      '''S|Quiero el nombre corregido. Lo demás se queda con mi familia.
F|Así lo haré. La copia antigua seguirá identificada en el archivo.
_|La inscripción se corrige sin convertir el recuerdo en una conversación obligatoria.'''],[
      ('opciones','Explicar las dos formas de guardar la corrección','S|El nombre puede verse aquí. Para el resto, prefiero una consulta discreta.'),
      ('discreto','Ofrecer primero una corrección discreta y preguntar','S|Gracias por preguntar. También quiero corregir el nombre público; solo el nombre.')],
      requiere=['LUM-01'],
      revisita='F|Iriael vio la copia. No tuve que pedirle otra historia para saber que estaba conforme.')
    arco('LUM-06','celin_lumensia,vec_lum_aneth',
      ['lum_taberna','lum_templo','lum_herreria','lum_templo'],[
      '''F|La campana suena torcida. Podría componer un toque que la esconda.
S|O podríamos averiguar por qué suena así.
F|Acabo de proponerle acompañamiento a una avería. Déjame empezar otra vez.''',
      '''S|Abajo traquetea, en el descanso golpea y arriba el soporte roza. No tienes que saber música para oír la diferencia.
F|Si añado otra nota solo tapo dónde mirar.
p|Probemos el mecanismo con la subida asegurada.''',
      '''vec_lum_uria|La pieza de sujeción está gastada. Puedo preparar un recambio común.
F|Entonces no hace falta una composición solemne.
S|Hace falta colocarla bien y volver a escuchar.''',
      '''_|El golpe termina limpio. Celin espera hasta que deja de vibrar.
F|No necesitaba que dijera nada más.
S|El recinto espiritual conserva su propio acceso. Podemos volver cuando corresponda.'''],[
      ('reparacion','Terminar la reparación y dejar la visita al templo para después','F|Hoy quiero escuchar esta campana como debía sonar.'),
      ('consultar','Preguntar por las condiciones del acceso espiritual','S|Puedo explicarte la oportunidad de entrar. Esta reparación no reemplaza sus requisitos.')],decision=3,
      requiere=['LUM-02'],
      revisita='F|A veces me quedo a escuchar el final de la campana. Sigue sin necesitar mi ayuda para terminar.')


def historias_slevferia():
    arco('SLV-01','aeren_slevferia,varek_slevferia',
      ['slv_archivo','slv_archivo','slv_canal','slv_archivo'],[
      '''F|Esta solicitud tiene respuesta. La otra todavía necesita una revisión.
S|Pregunté qué revisión. Mi herramienta envejece más deprisa que tu explicación.
p|Podemos seguir dónde quedó detenida.''',
      '''F|La recibí yo. No la remití porque tendría que recomendar una intervención que no comprendía.
S|Podías haberme pedido que la mostrara.
F|Puedo hacerlo ahora. También voy a explicar por qué no lo hice antes.''',
      '''S|El soporte deja pasar menos agua. Quiero reparar este borde, sin tocar la inscripción.
F|¿Cómo compruebo esa separación?
S|Ven aquí. Te la muestro antes de abrir nada.''',
      '''F|Remito la solicitud con el alcance observado. La demora fue mía y queda anotada.
S|Tendremos una autorización concreta. Con eso puedo empezar.
p|Y quien la revise sabrá qué se acordó.'''],[
      ('demostracion','Proponer una demostración conjunta del alcance','S|Traeré la pieza de muestra. Aeren podrá preguntar mientras la ve.'),
      ('etapas','Separar revisión de la inscripción y reparación del soporte','F|Dejaré las dos etapas y quién responde por cada una.')],
      revisita='F|Hoy remití una solicitud que no sabía resolver. Pude decirle al visitante quién sí podía.')
    arco('SLV-02','selme_slevferia,varek_slevferia',
      ['slv_recinto_aire','slv_taller','slv_canal','slv_recinto_aire'],[
      '''F|Cuando dijiste abrirla, pensé que ibas a retirar la inscripción.
S|Cuando dijiste conservarla, pensé que querías dejar roto el soporte.
p|¿Podemos ver la pieza antes de seguir discutiendo dos cosas distintas?''',
      '''S|Puedo fabricar una sujeción aparte. Esta ya no sostiene el agua como debería.
F|Si separas estos trazos, una lectura se pierde. Quiero mostrarte cuáles.
_|Varek deja la herramienta mientras Selme coloca una copia al lado del soporte.''',
      '''S|Aquí se puede probar sin romper nada. ¿Me autorizas a abrir este lado?
F|Ese lado sí. La inscripción queda fuera de la maniobra.
p|Dejen el acuerdo junto a la pieza, para quien trabaje después.''',
      '''F|El agua pasa y los trazos siguen legibles. Anotaré qué aprendimos de Varek.
S|Y yo qué no habría sabido sin tu copia.
_|Firman un acuerdo de trabajo concreto; no pretenden resolver con él todas sus diferencias.'''],[
      ('separar','Separar soporte e inscripción de forma reversible','S|Probamos el desmontaje antes de fijarlo. Selme comprueba la lectura.'),
      ('nuevo','Fabricar un soporte nuevo que deje visible el anterior','F|Conservamos el uso y la referencia. Se distinguirá qué pieza es nueva.')],
      requiere=['SLV-01'],
      revisita='F|Varek preguntó antes de usar el banco. Fue una pregunta pequeña; hoy nos ahorró una discusión grande.')
    arco('SLV-03','lurea_slevferia,vec_slv_hara',
      ['slv_posada','slv_boticaria','slv_mesa_comun','slv_posada'],[
      '''F|Esa entrada está cerrada. La de la izquierda está seca; iremos por allí.
S|No sabía si me aceptarían aquí.
F|Puedo ofrecerte esta noche. Dime primero qué necesitas para pasarla.''',
      '''S|Estoy cansada y perdí el abrigo. No vengo a pedir que alguien arregle todo hoy.
F|Podemos consultar por la atención que necesites. La cama no depende de esa respuesta.
vec_slv_nesel|Para un caso de alteración se puede presentar lo observado a Alindras.''',
      '''F|Antes ofrecí ayudar a más gente de la que podía alojar. Después me costó ofrecer una sola noche.
p|Puedes decir cuánto espacio tienes y con quién consultarás lo demás.
F|Tengo una cama seca y este abrigo. Eso sí existe.''',
      '''S|Me quedaré aquí esta noche. Mañana podemos revisar el siguiente paso.
F|La atención se pide aparte, sin prometer su resultado.
_|Lurea anota la estancia y deja un lugar para la respuesta que todavía no conoce.'''],[
      ('hospederia','Acordar alojamiento corto en la hospedería','S|Conozco las condiciones. Prefiero quedarme donde me las explicaron.'),
      ('casa','Consultar otra casa y dejar elegir a la visitante','S|Hoy elijo esta cama. Podemos guardar la otra opción para cuando haga falta.')],
      revisita='F|Hara durmió. Al despertar preguntó por el desayuno, no por una promesa que yo no pudiera cumplir.')
    arco('SLV-04','lurea_slevferia,vec_slv_isera',
      ['slv_posada','slv_camino','slv_exterior','slv_posada'],[
      '''p|Llevas un sendero dibujado en la bolsa.
F|Uno por el que suelo pasar sola. Siempre encuentro algo que hacer antes de enseñarlo.
p|Podemos ir cuando quieras, con las condiciones que necesite.''',
      '''F|Nos quedamos en la ruta y no recogemos plantas del recinto protegido.
S|El borde está marcado. Si cambia el paso, se vuelve a comprobar.
p|Acepto. Si otra vez prefiero no salir, te lo diré antes de entrar.''',
      '''F|Reconozco ese sonido desde pequeña. Aquí venía a escuchar sin tener que responder a nadie.
_|Una huella reciente cruza la ruta. Hay un rodeo señalizado antes del tramo ocupado.
F|Podemos compartir este lugar sin pedirle que sea distinto.''',
      '''F|Creí que tendría que vigilar cada paso. Hoy también pude mirar el camino.
p|Gracias por enseñarlo con tus condiciones.
F|Podemos volver. Y también puedo seguir viniendo sola.'''],[
      ('rodeo','Tomar el rodeo señalado','F|Es más tranquilo. Nos da tiempo para escuchar el tramo de arriba.'),
      ('despejar','Asegurar el paso ante la criatura confirmada','S|Desde aquí pueden retirarse. Nadie se aparta del sendero para perseguirla.')],
      requiere=['SLV-03'],encuentro={'ids':['ciervo_espino'],'solo_opcion':'despejar'},
      revisita='F|Volví sola ayer. Pensé en algo que podría enseñarte la próxima vez, sin sentir que tuviera que preparar todo.')
    arco('SLV-05','selme_slevferia,vec_slv_calenia',
      ['slv_recinto_aire','slv_archivo','slv_recinto_aire','slv_archivo'],[
      '''F|Estas dos páginas casi coinciden. ¿Cuál parece más antigua?
p|¿Por qué importa?
F|Una tiene mi comentario sin identificar. Quería que pareciera parte del texto.''',
      '''S|Yo cité esa línea. No supe que era una interpretación tuya.
F|La fuente admite otra lectura. Tengo que separar lo escrito, lo traducido y lo que propuse yo.
p|Podemos comprobar una muestra en vez de fingir certeza sobre todas las páginas.''',
      '''F|Este es el original. Aquí la traducción. Esta tercera parte lleva mi nombre y sigue abierta a revisión.
S|Ahora puedo entender en qué apoyaba la conclusión.
F|Ojalá te hubiera dado esas tres cosas desde el principio.''',
      '''F|Corrijo la copia que entregué. Lo que todavía no sabemos queda señalado.
S|Usaré esta versión y avisaré a quien recibió la anterior.
_|Selme firma su anotación sin esconderla dentro de una voz más antigua.'''],[
      ('margen','Identificar el comentario al margen','F|Estará al lado de la línea que interpreta, con mi firma.'),
      ('version','Preparar una versión de lectura separada','F|Podrán leer el original sin confundirlo con mis notas.')],
      requiere=['SLV-02'],
      revisita='F|Hoy alguien discutió mi interpretación. Pudo hacerlo porque sabía dónde empezaba mi voz.')
    arco('SLV-06','varek_slevferia,selme_slevferia',
      ['slv_taller','slv_canal','slv_canal','slv_taller'],[
      '''F|Solo vine a buscar una herramienta. El trabajo está terminado.
S|La que falta es la que presté para la revisión. ¿Por qué la necesitas otra vez?
_|Varek deja de ordenar la misma bolsa.''',
      '''F|Hay presión nueva en este lado. Quería corregirlo antes de que pareciera un fallo mío.
S|Tenemos que comprobar la causa antes de abrir la pieza.
p|Avisar también forma parte de sostener lo que reparaste.''',
      '''F|El obstáculo está junto al paso exterior. Puedo retirar la pieza cuando ese lado quede asegurado.
S|La inscripción no necesita tocarse.
_|La amenaza es visible desde el borde del canal; hay una maniobra de desvío preparada.''',
      '''F|Aquí está tu herramienta. Y el motivo de la segunda intervención, por escrito.
S|Esta vez no tuve que adivinar qué ibas a tocar.
F|Costó menos que esconderlo. Me habría servido saberlo antes.'''],[
      ('maniobra','Desviar la amenaza y asegurar la revisión','F|Esperaré a que el paso esté libre. No necesito vencer a nada para hacer mi oficio.'),
      ('combatir','Proteger la intervención con un combate corto','S|Retiramos a los vecinos y mantenemos una salida. La inscripción queda aparte.')],
      requiere=['SLV-02'],encuentro={'ids':['tejon_ferromante'],'solo_opcion':'combatir'},
      revisita='F|Traje la herramienta para devolverla, esta vez de verdad. Selme se rio antes de guardarla.')


def historias_extenia():
    arco('EXT-01','ulda_extenia,darel_extenia',
      ['ext_herreria','ext_registro','ext_muelle','ext_herreria'],[
      '''F|La puerta no se arregla porque yo levante algo pesado delante de ti. Se arregla cambiando esta bisagra.
p|Esa marca es tuya.
F|Sí. Aunque en el padrón haya otro nombre como autor.''',
      '''S|Aquí consta quien suministró la pieza. Tu marca y el recibo muestran otra cosa.
F|Reparé el lote. No necesito reclamarle a todo el mundo; necesito que este trabajo conste.
p|Pueden distinguir autoría de entrega.''',
      '''F|Esta es mi libreta. La retuvieron al pagar el lote; hoy hay testigos de que la recojo.
S|La cantidad coincide con el recibo. Revisaremos lo demostrado.
_|Ulda reclama su trabajo sin que la discusión se convierta en una amenaza.''',
      '''F|Aceptaré encargos con condiciones escritas y mi marca reconocida.
S|La entrada corregida distingue reparación y suministro.
F|Bien. Ahora sí podemos hablar de la puerta que sigue rota.'''],[
      ('lote','Corregir primero el lote comprobado','F|Prefiero cerrar este caso antes de convertir cada pieza en otra promesa.'),
      ('revision','Ofrecer una revisión voluntaria de otros recibos','S|Abrimos consulta para quien traiga pruebas. No afirmaremos que todo el padrón está mal.')],
      revisita='F|El cliente nuevo preguntó por la reparación, no por mi fuerza. Guardé su pedido junto al otro.')
    arco('EXT-02','nima_extenia,torven_extenia',
      ['ext_posada','extenia','ext_camino','ext_posada'],[
      '''F|¿Por dónde piensas volver? Esa vuelta es más larga, pero hay luz.
p|¿Aún sigues esperando al huésped de arriba?
F|Si cierro, tendrá que llamar. Si no cierro, mañana volveré a decir que no dormí por otra cosa.''',
      '''S|El turno evita la calle apagada. No hace falta detener a todos los vecinos para admitirlo.
F|Puedo orientar la vuelta, pero no encenderla solo por esperar.
p|Busquemos la pieza con quienes mantienen las luces.''',
      '''S|Podemos hacer la reparación de día. Si quieren recuperar el material de noche, la amenaza está comprobada.
F|Yo prepararé el aviso de la ruta que sí podemos usar.
_|La decisión incluye dónde retirarse antes de entrar al tramo inseguro.''',
      '''F|La luz está revisada y la ronda acordada. Hoy cierro a mi hora.
S|No prometemos seguridad en todas las calles. Esta sí tendrá un turno concreto.
F|Lo explicaré así, antes de entregar una llave.'''],[
      ('dia','Organizar la reparación de día con personal local','S|El grupo acompaña a los trabajadores. No necesitan exponerse a la calle de noche.'),
      ('noche','Recuperar el material con riesgo y retirada anunciados','F|Queda la salida señalada. Si no pueden continuar, vuelven por ella.')],
      encuentro={'ids':['bandido_costero'],'solo_opcion':'noche'},
      revisita='F|Ayer cerré a mi hora. El huésped encontró la luz y la indicación sin que yo lo esperara despierta.')
    arco('EXT-03','torven_extenia,darel_extenia',
      ['extenia','extenia','ext_registro','extenia'],[
      '''F|Nombre y puesto, por favor. No te estoy pidiendo una confesión.
_|Otra orden llega mientras Torven revisa el permiso de Asha. Su voz se vuelve más tensa.
F|Esta instrucción contradice lo que acabo de leer.''',
      '''vec_ext_asha|La mercancía corresponde a mi autorización. Léala aquí conmigo.
F|La resguardaré mientras consultamos. No voy a resolver la contradicción reteniéndote por no entenderla.
p|Dejen constancia de las dos instrucciones.''',
      '''S|La autorización está vigente. La otra orden describía un puesto distinto.
F|Necesito la corrección escrita y un contacto que pueda responder si vuelven a cuestionarla.
S|La firmaré por lo que comprobamos, no por quedar bien con nadie.''',
      '''F|Puedes abrir el puesto, Asha. Esta es la referencia que respalda el permiso.
vec_ext_asha|La próxima consulta puede empezar por leerlo antes de apartar las cajas.
F|Sí. También lo voy a anotar en el cambio de turno.'''],[
      ('testigos','Pedir revisión con los testigos presentes','F|Asha conserva su mercancía. La pregunta quedará respondida delante de quienes la oyeron.'),
      ('escrito','Acompañar la revisión escrita y entregar copia','S|La copia irá con el permiso para que no dependa de encontrarnos otra vez.')],
      revisita='F|Hoy pedí que me aclararan una orden. No cada duda tiene que convertirse en una persona detenida.')
    arco('EXT-04','ulda_extenia,vec_ext_turen',
      ['ext_herreria','ext_muelle','ext_herreria','ext_herreria'],[
      '''F|Así no. Gira la mano. Más... déjame, lo hago yo.
_|Ulda busca después una herramienta que no está en su sitio.
p|Turen salió con algo envuelto. Podemos preguntarle antes de suponer dónde fue.''',
      '''S|Tomé la herramienta sin permiso. Quería terminar un encargo sin que Ulda me parara.
p|¿Qué pasó?
S|Dañé la pieza. Quiero devolverla, pero pienso que entonces se terminó mi oportunidad.''',
      '''S|Aquí está. Esto es lo que hice y lo que no pude reparar.
F|No tenías permiso. Y yo tampoco dejaba un momento seguro para que aprendieras.
p|Pueden asumir las dos cosas sin esconder ninguna.''',
      '''F|Esta práctica será tuya. La revisamos antes de entregarla.
S|¿Puedo repetir el movimiento completo?
F|Sí. Hoy mi mano se queda fuera hasta que lo termines.'''],[
      ('prestamo','Acordar lista de préstamo y prácticas progresivas','F|Cada herramienta tendrá responsable y alcance. Aprender no exige tomarla a escondidas.'),
      ('guiadas','Empezar con sesiones guiadas y devolución comprobada','S|La devuelvo al terminar. Y explico si algo salió mal antes de irme.')],
      requiere=['EXT-01'],
      revisita='F|Turen terminó una pieza útil. No perfecta; útil. Hoy no tuve que quitarle la herramienta para corregirla.')
    arco('EXT-05','darel_extenia,vec_ext_ova',
      ['ext_registro','ext_muelle','ext_registro','ext_registro'],[
      '''F|Si faltara una fecha, ¿qué conclusión pondrías aquí?
p|¿Es una pregunta o un expediente real?
F|Real. Y la conclusión lleva mi firma. Dejé el hueco como si probara que no hubo traslado.''',
      '''vec_ext_eira|Recuerdo la entrega. Este recibo prueba el recorrido, no el día exacto.
F|Tengo que separar eso del testimonio. No puedo convertir una fecha dudosa en otra certeza.
p|Busca qué parte sí se puede respaldar.''',
      '''S|El depósito guarda la referencia de llegada. La fecha de salida sigue sin conservarse.
F|Entonces la corrección no llenará ese campo. Explicará por qué el permiso tiene otro respaldo.
_|Darel revisa su propia conclusión antes de pedir más pruebas a la familia.''',
      '''F|Interpreté el hueco como un hecho. Lo he corregido y dejo la duda identificada.
S|La familia recibirá una copia y el trámite que sí podemos sostener.
F|No les prometí una compensación que no sabemos dar. Hoy quería prometerla para acabar la conversación.'''],[
      ('nota','Anotar la duda y apoyar el permiso con evidencia alternativa','F|La fecha seguirá abierta. El traslado no se borra por eso.'),
      ('consulta','Ofrecer una consulta posterior sin suspender el permiso respaldado','S|Avisaremos si aparece otra referencia. Nadie tendrá que empezar este caso de nuevo.')],
      requiere=['EXT-01','EXT-03'],
      revisita='F|Hoy escribí que una fecha no consta. No escribí que nada pasó. Parecen pocas palabras hasta que alguien depende de ellas.')
    arco('EXT-06','nima_extenia,vec_ext_sena',
      ['ext_posada','ext_taberna','ext_camino','ext_posada'],[
      '''F|Tengo gente en habitaciones que antes contaba como libres. Dejar de contar no hizo aparecer sitio.
p|Ahora que podemos regresar, revisemos qué necesita cada persona.
F|Una quiere trasladarse. Otra aún no puede. No voy a darles la misma respuesta.''',
      '''S|Puedo ir a la otra casa si confirmamos el recorrido.
vec_ext_sen|Yo necesito quedarme cerca de atención. No podría hacer ese trayecto todavía.
F|Entonces reservo aquí para quien necesita quedarse y compruebo el traslado de Sena.''',
      '''torven_extenia|La ruta pública tiene relevo. El patio civil también puede autorizarse sin cruzar el control del palacio.
p|Revisaremos una de las dos y dejaremos indicaciones para volver.
F|Puedo ofrecer ayuda sin ofrecer toda la ciudad como si fuera mi posada.''',
      '''S|La otra casa confirmó el sitio y el recorrido. Me traslado por elección, no porque haya llegado última.
F|Sen conserva su habitación. Las nuevas llegadas conocerán los cupos que de verdad tenemos.
_|Nima abre la puerta sin volver a borrar una lista para fingir más espacio.'''],[
      ('publica','Usar la ruta pública comprobada con testigos','F|La indicación irá en la entrada, con el turno de quien responde.'),
      ('patio','Coordinar la salida civil autorizada por el patio','F|No la ofreceremos hasta confirmar el paso. La llave irá con quien recibe.')],
      requiere=['EXT-02'],condiciones=['ext_retorno'],
      revisita='F|Puedo decir cuántas plazas quedan. Todavía me cuesta cuando son cero; ahora busco ayuda sin inventar una más.')


def historias_quazelia():
    arco('QAZ-01','safira_quazelia,vec_qaz_lumo',
      ['qaz_oficina','qaz_comedor','qaz_oficina','qaz_oficina'],[
      '''F|¿Qué quieres recuperar primero? El traductor ha puesto que deseas volver a ser propietario del mar.
p|Quise decir que perdí cosas en él.
F|Entonces volveré a preguntar antes de guardar esa frase.''',
      '''S|Mi entrevista dice que rechacé ayuda. Dije que no sabía qué pedir aún.
F|La respuesta quedó sin la pregunta que la acompañaba.
p|Podemos reconstruir quién citó a quién.''',
      '''vec_qaz_suli|La grabación conserva la pausa. El registro convirtió una duda en una decisión.
F|Yo validé la transcripción. Tengo que avisar a quien usó mi copia.
S|Quiero que corrijan eso; no que vuelvan a interrogarme toda la vida.''',
      '''F|Este es el registro corregido. Antes de confirmar otra frase, te mostraré cómo quedó.
S|Lo comprobaré. Todavía no tengo que saber qué pedir.
F|No. Podemos empezar por lo que necesitas hoy.'''],[
      ('expediente','Corregir el expediente y avisar a quienes lo consultaron','F|La atribución no se hizo pública. Repararé su recorrido sin exponer a Lumo.'),
      ('confirmar','Revisar con Lumo la corrección antes de transmitirla','S|Puedo confirmar esta frase. No significa que quiera contar las demás.')],
      condiciones=['qaz_acogida'],
      revisita='F|Hoy devolví una frase al visitante para que la revisara. Cambió una palabra que yo creía obvia.')
    arco('QAZ-02','asani_quazelia,vec_qaz_nia',
      ['qaz_camino','qaz_camino','qaz_taller','qaz_camino'],[
      '''F|Buen regreso, Remache. Otra vez. Y otra... ¿está siguiendo exactamente el mismo aviso?
p|Pasa por esa señal y vuelve aquí.
F|Esa condición la cambié yo ayer.''',
      '''F|En esta marca interpreta llegada; en la siguiente, regreso. Las dos lo mandan a deshacer el mismo paso.
S|Mantengo el relevo mientras lo revisas. La vigilancia no se queda vacía.
p|Podemos anotar la secuencia sin tocar toda la red.''',
      '''vec_qaz_zuri|Una corrección local puede probarse aquí antes de enviarla a otros caminos.
F|Quería que la actualización resolviera todos los avisos. Primero debo comprobar este.
_|Asani aparta la orden general y prepara una prueba limitada.''',
      '''F|Recorrió el tramo y volvió cuando correspondía. La señal anterior ya protegía bien esta parte.
S|Entonces anotamos qué cambió y qué conserva.
F|Remache, hoy no necesitas perseguir hojas hasta el mar.'''],[
      ('condicion','Probar una condición local corregida','F|La prueba queda aislada. Zuri la revisará conmigo antes de extenderla.'),
      ('senal','Modificar la señal física que resultaba ambigua','F|La gente también la confundía. Nia comprobará si ahora se entiende desde la entrada.')],
      condiciones=['qaz_acogida'],
      revisita='F|Remache volvió una vez, no cinco. No sé si tiene opinión sobre eso; yo sí.')
    arco('QAZ-03','temba_quazelia,vec_qaz_kesi',
      ['qaz_boticaria','qaz_boticaria','qaz_taller','qaz_boticaria'],[
      '''F|Pulsa aquí y gira... no, tu mano va al otro lado. Espera: el mando no lo explica.
p|Tú lo usas cada día. Yo no había visto uno igual.
F|Entonces estoy corrigiendo tus manos por mi falta de indicaciones.''',
      '''S|Todo esto es material de práctica. La batería se agotó; nadie recibe atención mientras probamos el aparato.
F|Fuera del taller no tendrán el recambio que doy por hecho.
p|Las instrucciones deben servir sin tenerte aquí al lado.''',
      '''vec_qaz_mosi|Esta pieza puede cambiarse con herramientas comunes. El otro módulo requiere nuestro banco.
F|Kesi, explica cómo lo usarías. Intentaré no terminar tus frases.
S|Empiezo por lo que debo revisar antes de abrir el paquete.''',
      '''F|Aquí están uso, límites y recambios. Es un paquete pequeño; no reemplaza todo lo que perdieron.
S|La atención la sigue indicando personal capacitado.
F|Y si algo se entiende mal, quiero que me lo cuenten antes de que falle.'''],[
      ('manual','Preparar un kit manual con componentes comunes','F|Menos piezas especiales. Más instrucciones que se puedan comprobar mirando.'),
      ('mixto','Preparar un kit mixto con recambios disponibles','F|Incluimos cómo usarlo cuando el módulo no tenga energía. Eso también debe estar en el papel.')],
      condiciones=['qaz_acogida'],
      revisita='F|Kesi cambió el orden de dos instrucciones. Nadie necesitó que estuviera al lado para comprenderlas.')
    arco('QAZ-04','denko_quazelia,vec_qaz_makena',
      ['qaz_posada','qaz_comedor','qaz_comedor','qaz_posada'],[
      '''F|Estoy practicando tu nombre. El traductor insiste en que invite a una pala.
p|[player_name]. Puedes preguntarlo otra vez.
F|Primero pondré sitio para quienes ya han llegado. No voy a llenar sillas con deseos.''',
      '''S|Hay platos sencillos y tiempo para elegir. Quien no quiera conversar puede sentarse igual.
F|¿Mesa común o dejamos cada plato separado?
p|Lo preguntaremos a quienes estén aquí, sin decidir por los ausentes.''',
      '''F|Iba a preguntar por quien falta. He visto cómo miraste esa silla.
p|Hoy no quiero explicarlo.
F|Entonces hoy no lo explicas. La comida sigue al alcance.''',
      '''F|Yo también guardo una receta que aprendí de alguien a quien extraño. A veces quiero contarla; a veces solo cocinarla.
p|Hoy puedo quedarme un rato.
F|Y pedir otra sopa. No tienes que contarme la guerra para eso.'''],[
      ('silencio','Compartir la mesa sin pedir recuerdos','F|Hay compañía aunque no llenemos todos los silencios.'),
      ('recuerdo','Preguntar si alguien quiere compartir un recuerdo elegido','F|Solo quien quiera. Si hoy no quiere nadie, comemos igual.')],
      condiciones=['qaz_acogida'],
      revisita='F|Tu sitio no obliga a conversar. Me alegra verte, incluso cuando vienes solo por la sopa.')
    arco('QAZ-05','denko_quazelia,asani_quazelia',
      ['qaz_posada','qaz_muelle','qaz_costa','qaz_posada'],[
      '''F|Encontraron restos cerca de la costa. Iba a decir que encontraron tus cosas; todavía no sabemos cuáles.
p|Podemos comprobarlo sin prometer que volverá todo.
F|Quiero preguntar qué te serviría recuperar, si algo sirve.''',
      '''S|El acceso tiene riesgo. Una tabla identificable y parte de la tela quedaron en un lote cercano.
F|Me quedo en zona segura. No ayudaría que tuvieran que buscarme a mí también.
p|Revisaremos lo recuperable sin dar por perdido otra vez lo que conservamos.''',
      '''_|El lote está fuera del tramo profundo. Hay una ruta protegida más larga y fauna junto al paso corto.
S|Marqué los dos accesos y su regreso.
p|Si la pieza no se puede sacar, lo diremos. No tendremos que inventar otra para compensarlo.''',
      '''F|Esto fue lo que volvió: material de uso, no todas las pertenencias del barco.
p|Puedo decidir qué reparar después. Hoy me sirve saber qué encontramos.
F|Si algo merece una historia, puede esperar hasta que quieras contarla.'''],[
      ('protegida','Recuperar el lote por la ruta protegida','S|Es más largo. Los restos accesibles siguen ahí sin obligarnos a entrar al tramo peligroso.'),
      ('combatir','Proteger el paso corto frente a la fauna','F|Esperaré en la marca segura. Nadie arriesga otra vida para completar una colección.')],
      requiere=['QAZ-04'],condiciones=['qaz_acogida'],
      encuentro={'ids':['medusa_campana'],'solo_opcion':'combatir'},
      revisita='F|No pregunto por el mar cada vez que te sientas. Si quieres hablar de lo que recuperamos, estoy aquí.')
    arco('QAZ-06','asani_quazelia,temba_quazelia',
      ['qaz_camino','qaz_puesto','qaz_exterior','qaz_camino'],[
      '''F|Este tramo ya funciona como probamos. Hasta aquí llega la red.
S|La última parte la dijiste más bajo. A los visitantes también les hace falta saberla.
p|¿La señal explica dónde termina la protección?''',
      '''vec_qaz_kena|Una persona leyó la marca como si el robot siguiera con ella. Volvió cuando notó que no era así.
F|No avisamos con palabras comprensibles.
S|Podemos indicar límite, preparación y a quién pedir ayuda antes de salir.''',
      '''F|Remache se queda en la referencia. Nosotros entramos con equipo y una vuelta comprobada.
_|Un cable dañado dejó ilegible parte de la marca. Hay vegetación alrededor y fauna más allá.
p|Reparamos una referencia. No necesitamos prometer que todo el bosque será seguro.''',
      '''F|Hasta aquí protege la red. Fuera hay criaturas y rutas que deben prepararse por separado.
S|Aquí se explica qué revisar y dónde consultar por suministros.
F|Me gusta más poder explicar un límite que venderles un camino perfecto.'''],[
      ('desviar','Desviar el cable y conservar la vegetación','F|La referencia sigue visible sin abrir más terreno del que acordamos.'),
      ('despejar','Despejar el tramo pequeño autorizado y proteger el trabajo','S|La zona de intervención queda marcada. El resto del bosque no es parte del encargo.')],
      requiere=['QAZ-02'],condiciones=['qaz_acogida'],
      encuentro={'ids':['camaleon_vitreo'],'solo_opcion':'despejar'},
      revisita='F|Hoy un viajero preguntó por el límite antes de salir. Pude ayudarle sin prometer acompañarlo a todas partes.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fuentes',type=Path,default=FUENTES)
    escribir(parser.parse_args().fuentes)

