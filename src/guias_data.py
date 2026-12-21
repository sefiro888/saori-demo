# -*- coding: utf-8 -*-
"""Contenido ampliado para SEO de cada tratamiento: guía, preguntas extra y títulos.
Lo inserta src/guias.py en las páginas ya generadas (idempotente)."""

# Títulos de pestaña (<title>, og:title, twitter:title). Máx. ~60 caracteres.
TITULOS = {
    "hifu": "HIFU en Huelva: lifting sin cirugía desde 65 € | Saori",
    "diatermia": "Diatermia facial y corporal en Huelva | Estética Saori",
    "kinesiolifting-facial": "Kinesiolifting facial en Huelva: lifting manual | Saori",
    "masaje-bruxismo": "Masaje para el bruxismo en Huelva · 55 € | Saori",
    "plasma-pen": "Plasma Pen en Huelva: párpados, manchas y verrugas | Saori",
    "tratamientos-faciales": "Tratamientos faciales en Huelva desde 54 € | Saori",
    "ipl": "IPL facial en Huelva: manchas, rojeces y acné | Saori",
    "dermapen": "Dermapen en Huelva: microneedling desde 65 € | Saori",
    "radiofrecuencia-fraccionada": "Radiofrecuencia fraccionada en Huelva: marcas de acné | Saori",
    "electroporacion": "Electroporación facial sin agujas en Huelva | Saori",
    "biopen-ems": "Biopen + EMS reafirmante en Huelva · 80 € | Saori",
    "limpieza-saori": "Limpieza facial profunda en Huelva · 58 € | Saori",
    "limpieza-zensy": "Limpieza Zensy con ultrasonidos en Huelva · 68 € | Saori",
    "punta-de-diamante": "Punta de diamante en Huelva: piel pulida al instante | Saori",
    "depilacion-ipl": "Depilación IPL en Huelva desde 10 € por zona | Saori",
}

UBI = "en nuestro centro de la calle Diego de Almagro, en Huelva"

GUIAS = {
"electroporacion": {
 "intro": "La electroporación es una de las formas más cómodas de nutrir la piel en profundidad. Aquí te contamos cómo funciona, qué activos usamos, cuándo se nota y cómo encaja con el resto de tus tratamientos.",
 "bloques": [
  ("Cómo funciona sin agujas", "La piel es una barrera que protege, pero también impide que muchos activos lleguen donde hacen falta. La electroporación aplica impulsos eléctricos suaves que abren durante unos instantes pequeños canales en la piel. Por esos canales penetran los principios activos que elegimos para ti y, al terminar, la piel recupera su estado normal. No hay pinchazos ni heridas, así que es una alternativa cómoda a la mesoterapia con agujas."),
  ("Qué activos elegimos", "Cada piel pide algo distinto. Si está deshidratada, trabajamos con activos hidratantes como el ácido hialurónico. Si está apagada, buscamos luminosidad con vitaminas. Si ha perdido firmeza, elegimos activos reafirmantes, y si está sensible, activos calmantes. Lo decidimos en tu diagnóstico facial, mirando tu piel de cerca, para que cada sesión tenga un objetivo claro."),
  ("Rostro y cuerpo", "En el rostro, la electroporación aporta jugosidad, luz y elasticidad, y es perfecta como cierre de una limpieza o de un tratamiento con tecnología. En el cuerpo se usa para llevar activos a zonas concretas que quieres mejorar. En ambos casos el objetivo es el mismo: que lo que aplicamos llegue más hondo y rinda más."),
  ("Para quién no es", "Al trabajar con impulsos eléctricos, no se recomienda en embarazo, con marcapasos u otros dispositivos electrónicos implantados, ni sobre zonas con heridas o infecciones. Si tienes alguna duda sobre tu salud, cuéntanoslo en el diagnóstico y lo valoramos contigo antes de empezar."),
 ],
 "faqs": [
  ("¿Qué diferencia hay entre electroporación y mesoterapia?", "Las dos buscan que los activos lleguen más profundo. La mesoterapia lo hace con microinyecciones; la electroporación, con impulsos eléctricos y sin agujas. Por eso es más cómoda, no deja marcas y te permite seguir con tu día al salir del centro."),
  ("¿Cada cuánto conviene hacerla?", "Depende de tu piel y del objetivo. Lo normal es hacer varias sesiones seguidas al principio y después mantener. En tu diagnóstico te proponemos un plan concreto, sin compromiso."),
  ("¿Dónde puedo hacerme la electroporación en Huelva?", f"La realizamos {UBI}. Puedes pedir cita o preguntarnos lo que necesites por WhatsApp."),
 ],
},
"depilacion-ipl": {
 "intro": "Si estás pensando en olvidarte de la cuchilla y la cera, aquí tienes todo lo que conviene saber sobre la depilación IPL: cómo funciona, cómo prepararte, qué esperar de las sesiones y por qué los resultados son progresivos.",
 "bloques": [
  ("Por qué funciona por sesiones", "El vello no crece todo a la vez: cada pelo pasa por una fase de crecimiento, una de reposo y una de caída. La luz pulsada solo actúa sobre el vello que está en fase de crecimiento, porque es cuando el folículo tiene más melanina y está unido al pelo. Por eso hacen falta varias sesiones espaciadas: en cada una tratamos el vello que está activo en ese momento, y poco a poco sale menos, más fino y más débil."),
  ("Cómo prepararte antes de la sesión", "Rasura la zona uno o dos días antes, nunca con cera ni pinzas, porque necesitamos que la raíz esté en su sitio. Evita tomar el sol o usar autobronceador en los días previos y acude con la piel limpia, sin cremas ni desodorante en la zona. Si tomas algún medicamento que aumente la sensibilidad al sol, coméntanoslo antes."),
  ("Qué sentirás y qué cuidados seguir", "Durante la aplicación se nota un calor rápido, como un pequeño pellizco, que la mayoría de las clientas tolera muy bien. Después puede quedar la piel algo enrojecida durante unas horas. Esos días conviene evitar el sol directo, las saunas y el deporte intenso, hidratar la zona y usar protección solar si queda al aire."),
  ("Precios claros por zona", "En la calculadora de esta página puedes elegir tus zonas y ver al momento el precio por sesión, desde 10 € por zona. Si vas a tratar varias, nuestros packs de depilación te salen más a cuenta. Envíanos tu selección por WhatsApp y te damos cita."),
 ],
 "faqs": [
  ("¿Es lo mismo IPL que láser?", "No exactamente. El láser emite una sola longitud de onda y la IPL emite luz en un rango más amplio. Las dos funcionan a partir de la melanina del vello. En el centro te explicamos qué puedes esperar con tu tipo de piel y de vello."),
  ("¿Puedo depilarme con IPL en verano?", "Se puede, pero con cuidado: la piel no debe estar bronceada ni recibir sol directo justo antes y después de la sesión. Muchas clientas prefieren empezar en otoño o invierno para llegar al verano con el vello ya reducido."),
  ("¿Sirve para todo tipo de vello?", "La luz actúa sobre la melanina, así que funciona mejor en vello oscuro. El vello muy claro, canoso o pelirrojo responde menos. En la valoración miramos tu vello y tu piel y te decimos con sinceridad qué resultados puedes esperar."),
  ("¿Dónde está el centro de depilación IPL en Huelva?", f"Estamos {UBI}. Pide tu cita por WhatsApp y te asesoramos."),
 ],
},
"limpieza-zensy": {
 "intro": "La limpieza Zensy combina una limpieza facial profesional con la tecnología de ultrasonidos. Te explicamos para qué pieles es ideal, qué la diferencia de otras limpiezas y cómo mantener el resultado en casa.",
 "bloques": [
  ("Qué hace el ultrasonido en tu piel", "La espátula de ultrasonidos vibra a una frecuencia muy alta. Esa vibración, junto con el agua, ayuda a despegar las células muertas, el exceso de sebo y los restos que se acumulan en el poro, sin frotar ni irritar. A la vez, la piel recibe un suave micromasaje que la deja oxigenada, fresca y lista para absorber mejor el tratamiento que aplicamos después."),
  ("Zensy, Saori o Hidrafacial", "Las tres son limpiezas profundas, pero con enfoques distintos. La limpieza Saori se basa en maniobras manuales suaves y es ideal como primer paso. Zensy añade los ultrasonidos para trabajar a fondo el poro y el sebo, por eso encaja muy bien con pieles mixtas o grasas. La Hidrafacial aporta además un extra de hidratación. Si no sabes cuál elegir, lo decidimos juntas en tu diagnóstico."),
  ("Cada cuánto hacerla", "La piel se renueva aproximadamente cada mes, así que una limpieza profesional cada cuatro a seis semanas ayuda a mantener el poro limpio y la piel equilibrada. En pieles con tendencia grasa o con imperfecciones puede convenir algo más a menudo al principio."),
  ("Cómo mantener el resultado en casa", "Limpia tu piel mañana y noche con un producto adecuado a tu tipo de piel, hidrátala aunque sea grasa y usa protección solar a diario. Evita apretar granitos o puntos negros, porque marcan la piel e inflaman el poro. En la sesión te recomendamos la rutina que mejor encaja contigo."),
 ],
 "faqs": [
  ("¿Puedo maquillarme después de la limpieza Zensy?", "Lo ideal es dejar la piel respirar el resto del día. Si tienes un evento, mejor reserva la limpieza uno o dos días antes para llegar con la piel luminosa y sin rojeces."),
  ("¿Cuánto cuesta la limpieza Zensy?", "La limpieza Zensy cuesta 68 € e incluye el diagnóstico de tu piel. Si quieres un acabado aún más fino, puedes añadir la punta de diamante por 15 € más."),
  ("¿Dónde hacerme una limpieza facial con ultrasonidos en Huelva?", f"La realizamos {UBI}. Escríbenos por WhatsApp y te damos cita."),
 ],
},
"biopen-ems": {
 "intro": "Biopen + EMS es nuestro tratamiento reafirmante a dos niveles: piel y músculo en la misma sesión. Te explicamos cómo trabaja cada tecnología, qué resultados puedes esperar y para quién está pensado.",
 "bloques": [
  ("Dos niveles, un mismo objetivo", "La flacidez no depende solo de la piel. Con los años perdemos colágeno, y la piel se vuelve más fina y menos elástica, pero también se relaja la musculatura que sujeta el rostro. Por eso combinamos dos tecnologías: el Biopen trabaja la calidad de la piel y la EMS trabaja el tono muscular. Así el efecto lifting es más completo que trabajando solo una de las dos."),
  ("Biopen: calidad de piel", "El Biopen es un dispositivo de microneedling que crea microcanales controlados en la piel. Esos microcanales activan sus mecanismos naturales de reparación y estimulan la producción de colágeno, y además permiten que los activos que aplicamos penetren mejor. El resultado es una piel más tersa, con mejor textura y más luminosa."),
  ("EMS: tono muscular", "La EMS, o electroestimulación muscular, envía impulsos suaves que hacen trabajar los músculos del rostro de forma controlada. Es como un entrenamiento para la cara: ayuda a tonificar, a redefinir el óvalo y a dar sensación de rostro más levantado. Se nota como un ligero hormigueo y pequeñas contracciones, y no resulta molesto."),
  ("Para quién no es", "Al incluir microneedling y corrientes, no se recomienda en embarazo, con marcapasos u otros dispositivos electrónicos implantados, con acné activo o infecciones en la zona, ni con heridas abiertas. Si tienes alguna duda, la valoramos contigo en el diagnóstico."),
 ],
 "faqs": [
  ("¿A partir de qué edad se recomienda?", "No hay una edad fija. Se recomienda cuando empiezas a notar pérdida de firmeza, el óvalo menos definido o la piel más fina. En el diagnóstico vemos si es el momento y si es el tratamiento que más te conviene."),
  ("¿Puedo seguir con mi día después?", "Sí. La piel puede quedar algo enrojecida unas horas por el microneedling. Esos días conviene evitar el maquillaje, el sol directo y las saunas, y usar protección solar."),
  ("¿Dónde hacerme Biopen + EMS en Huelva?", f"Lo realizamos {UBI}. La sesión cuesta 80 €. Pide tu cita por WhatsApp."),
 ],
},
"punta-de-diamante": {
 "intro": "La punta de diamante es el extra que convierte tu limpieza en una piel de seda. Aquí te contamos qué es la microdermoabrasión, qué consigues, cada cuánto hacerla y cómo cuidar la piel después.",
 "bloques": [
  ("Qué es la microdermoabrasión con punta de diamante", "Es una exfoliación mecánica profesional. Un cabezal con superficie de diamante recorre la piel y retira suavemente la capa más superficial de células muertas, mientras una ligera aspiración arrastra los restos y activa la microcirculación. No usa productos químicos, así que es una exfoliación muy controlada, que se ajusta a la sensibilidad de cada piel."),
  ("Por qué potencia lo que viene después", "Cuando la capa de células muertas se acumula, la piel se ve apagada y los productos se quedan en la superficie. Al retirarla, la piel queda lista para absorber mucho mejor los activos y la tecnología que aplicamos a continuación. Por eso decimos que potencia los resultados de tu tratamiento: lo que viene después rinde más."),
  ("Para qué pieles es ideal", "Es ideal para pieles con textura irregular, poro visible, tono apagado o pequeñas marcas superficiales. También para quien quiere un efecto buena cara inmediato antes de un evento. En pieles muy sensibles, con rosácea activa o con acné inflamado lo valoramos antes y, si no conviene, te proponemos otra opción."),
  ("Cuidados después de la sesión", "La piel queda muy suave y algo más sensible, así que esos días hidrátala bien, usa protección solar y evita exfoliantes en casa, ácidos fuertes y el sol directo. Lo normal es poder maquillarse al día siguiente."),
 ],
 "faqs": [
  ("¿Cada cuánto puedo hacerme la punta de diamante?", "Como extra de tu limpieza, puedes añadirla en cada sesión, normalmente cada cuatro a seis semanas. En el diagnóstico vemos qué frecuencia le sienta mejor a tu piel."),
  ("¿Se puede hacer sola, sin limpieza?", "La ofrecemos como suplemento de 15 € sobre tu limpieza facial, porque es donde mejor resultado da: primero limpiamos y después pulimos la piel."),
  ("¿Dónde hacerme la punta de diamante en Huelva?", f"La realizamos {UBI}. Pídela al reservar tu limpieza por WhatsApp."),
 ],
},
"masaje-bruxismo": {
 "intro": "Si te levantas con la mandíbula cargada, dolor de cabeza o el cuello tenso, puede que el bruxismo tenga mucho que ver. Te explicamos cómo te ayuda este masaje, qué incluye y qué puedes hacer en casa entre sesiones.",
 "bloques": [
  ("Señales de que aprietas la mandíbula", "Muchas personas aprietan los dientes sin darse cuenta, sobre todo de noche o en momentos de estrés. Algunas señales habituales son despertarte con la mandíbula cansada o dolorida, dolor de cabeza en las sienes, chasquidos al abrir la boca, tensión en el cuello y los hombros o desgaste en los dientes. Si te reconoces en varias, este masaje puede darte mucho alivio."),
  ("Por qué trabajamos también el pecho y el cuello", "La tensión de la mandíbula no se queda en la mandíbula. Los músculos de la cara, el cuello, los hombros y el pecho están conectados, y cuando unos se cargan, los demás compensan. Por eso empezamos más abajo, soltando el pecho y el cuello, y subimos poco a poco hasta la cara y la boca. Así la relajación es más profunda y dura más."),
  ("El masaje intrabucal, paso a paso", "Algunos de los músculos que más trabajan al apretar solo se pueden alcanzar desde dentro de la boca. Con guantes y con mucha suavidad, trabajamos esos puntos de tensión. Te avisamos antes de cada paso y adaptamos la presión a lo que toleras, así que en todo momento tienes el control."),
  ("Qué puedes hacer en casa", "Fíjate durante el día si aprietas los dientes: en reposo, los labios se tocan pero los dientes no. Aplica calor suave en la mandíbula por la noche, cuida tu postura frente al ordenador y el móvil y busca momentos para respirar despacio. Si tu dentista te ha indicado una férula, úsala: el masaje la complementa, no la sustituye."),
 ],
 "faqs": [
  ("¿Cada cuánto conviene hacerse el masaje?", "Depende de cuánta tensión acumules. Al principio puede ayudar hacer varias sesiones más seguidas y después espaciarlas para mantener. Te orientamos según cómo respondas a la primera."),
  ("¿El masaje cura el bruxismo?", "No, el bruxismo tiene causas que conviene valorar con tu dentista o tu médico. El masaje libera la tensión acumulada y alivia sus efectos en la mandíbula, la cara y el cuello, y complementa el tratamiento que te hayan indicado."),
  ("¿Dónde hacerme un masaje para el bruxismo en Huelva?", f"Lo realizamos {UBI}. La sesión dura unos 40 minutos y cuesta 55 €. Pide tu cita por WhatsApp."),
 ],
},
"tratamientos-faciales": {
 "intro": "Elegir un tratamiento facial no debería ser una lotería. En esta guía te contamos cómo trabajamos cada tipo de piel, por qué empezamos siempre con un diagnóstico y cómo combinamos los tratamientos para que veas resultados.",
 "bloques": [
  ("Empezamos por conocer tu piel", "Antes de recomendarte nada, analizamos tu piel con detalle: su hidratación, su sensibilidad, el poro, las manchas y la textura. Con esa información te proponemos el tratamiento que de verdad necesita, y no el que está de moda. El diagnóstico cuesta 20 € y es gratis si lo haces con tu limpieza facial."),
  ("Manchas y melasma", "Las manchas aparecen por el sol, las hormonas o la inflamación, y el melasma es especialmente persistente. Por eso las trabajamos con constancia, combinando tratamientos despigmentantes, activos específicos y, sobre todo, protección solar diaria. Nuestro tratamiento Bright despigmentante está pensado para este objetivo."),
  ("Pieles sensibles, rosácea y barrera dañada", "Una piel que se enrojece, pica o tira suele tener la barrera debilitada. Antes de buscar luz o firmeza, hay que calmarla y repararla. Para eso tenemos el tratamiento para pieles sensibles y rosácea y el hidratante reparador de barrera, que devuelven el equilibrio a la piel para que después tolere mejor otros tratamientos."),
  ("Luz, hidratación y renovación", "Si tu piel está apagada, el Bright iluminador le devuelve la luz. Si está áspera o con textura irregular, la Exfoliación Pro la renueva. Y si quieres resultados más profundos, podemos combinar estos tratamientos con tecnología como el Dermapen, la IPL o la radiofrecuencia, siempre en un plan adaptado a ti."),
 ],
 "faqs": [
  ("¿Cuántas sesiones necesito para ver resultados?", "Desde la primera sesión notarás la piel más cuidada, pero los cambios en manchas, textura o sensibilidad se consiguen con constancia. En tu diagnóstico te proponemos un plan realista, con el número de sesiones orientativo."),
  ("¿Puedo combinar varios tratamientos faciales?", "Sí, y a menudo es lo que mejor funciona. Lo importante es hacerlo en el orden adecuado y respetando los tiempos de la piel. Lo planificamos contigo para que cada tratamiento sume."),
  ("¿Dónde hacerme un tratamiento facial en Huelva?", f"Estamos {UBI}. Los tratamientos faciales empiezan en 54 €. Pide tu diagnóstico por WhatsApp."),
 ],
},
"kinesiolifting-facial": {
 "intro": "El kinesiolifting es un lifting facial hecho solo con las manos. Te contamos en qué se diferencia de un masaje facial, qué resultados puedes esperar y por qué lo relajante también forma parte del resultado.",
 "bloques": [
  ("Más que un masaje facial", "Un masaje facial convencional relaja y mejora la circulación de la superficie. El kinesiolifting va más allá: trabaja sobre la fascia, el tejido que envuelve los músculos, y sobre los propios músculos del rostro y el cuello. Liberamos las zonas que están tensas y activamos las que han perdido tono, para devolver al rostro su equilibrio y un contorno más definido."),
  ("Qué cambios puedes notar", "Al soltar la tensión y mejorar la circulación, el rostro se ve más descansado, con menos hinchazón, más luminoso y con el óvalo más marcado. Muchas clientas notan también que el gesto se relaja: la frente, el entrecejo y la mandíbula dejan de estar tan contraídos. Es un resultado natural, sin aparatos ni productos agresivos."),
  ("Neuroestética: relajarte también cuenta", "El estrés se refleja en la cara: apretamos la mandíbula, fruncimos el ceño y la piel se apaga. Por eso el kinesiolifting cuida también el sistema nervioso. Durante la sesión el cuerpo baja revoluciones, y esa relajación profunda forma parte del efecto que ves después en el espejo."),
  ("Cómo combinarlo", "Por ser manual, el kinesiolifting combina muy bien con otros tratamientos. Puedes alternarlo con tecnologías como el HIFU o la radiofrecuencia para trabajar la firmeza desde distintos frentes, o con una limpieza para cuidar la piel por fuera mientras trabajamos el músculo por dentro."),
 ],
 "faqs": [
  ("¿Cada cuánto debo hacerme el kinesiolifting?", "Al principio suele recomendarse hacer varias sesiones más seguidas para notar el cambio, y después mantener cada cierto tiempo. Te proponemos una pauta según tu rostro y tu objetivo."),
  ("¿Tiene alguna contraindicación?", "Al ser una técnica manual, es apta para casi todo el mundo. Lo evitamos sobre zonas con heridas, infecciones o inflamación, y si te has hecho recientemente algún tratamiento con rellenos, cuéntanoslo para adaptar la sesión."),
  ("¿Dónde hacerme kinesiolifting facial en Huelva?", f"Lo realizamos {UBI}. Escríbenos por WhatsApp y te damos cita."),
 ],
},
"dermapen": {
 "intro": "El Dermapen es uno de los tratamientos más completos para mejorar la calidad de la piel. Te explicamos cómo funciona el microneedling, cómo elegimos el cóctel de activos y qué cuidados seguir para sacarle el máximo partido.",
 "bloques": [
  ("Cómo funciona el microneedling", "El Dermapen es un dispositivo con microagujas que crean miles de microcanales en la piel, de forma rápida y controlada. La piel interpreta esos microcanales como pequeñas lesiones y pone en marcha su reparación natural, fabricando colágeno y elastina nuevos. Al mismo tiempo, esos canales permiten que los activos que aplicamos lleguen mucho más profundo que con una crema."),
  ("Un cóctel para cada objetivo", "Tenemos trece opciones de activos, y elegimos la tuya según lo que quieras mejorar. Para hidratar, ácido hialurónico o salmón. Para manchas, ácido tranexámico. Para la firmeza, colágeno, efecto lifting o DMAE. Para las líneas de expresión, efecto botox. Y para regenerar, exosomas. Los precios van de 65 € a 80 € la sesión."),
  ("Qué esperar después", "Al terminar, la piel queda enrojecida, como después de un día de sol, y esa rojez suele bajar en uno o dos días. La piel puede notarse algo tirante o descamarse un poco los días siguientes. Esos días evita el maquillaje, el sol directo, la sauna, la piscina y los exfoliantes, y usa protección solar a diario."),
  ("Para quién no es", "No se recomienda en embarazo, con acné activo o inflamado, con herpes o infecciones en la zona, con heridas, si tomas isotretinoína o tienes tendencia a cicatrices queloides. Si tienes dudas, lo valoramos contigo en el diagnóstico."),
 ],
 "faqs": [
  ("¿Sirve para las marcas de acné?", "El microneedling ayuda a mejorar la textura y las marcas superficiales. Para cicatrices de acné más profundas solemos recomendar la radiofrecuencia fraccionada, o una combinación de ambos tratamientos. Lo vemos en tu diagnóstico."),
  ("¿Puedo hacerme Dermapen en verano?", "Se puede, siempre que uses protección solar a diario y evites el sol directo los días después de la sesión. Si vas a exponerte mucho al sol, es mejor esperar."),
  ("¿Dónde hacerme Dermapen en Huelva?", f"Lo realizamos {UBI}. La sesión va de 65 € a 80 € según el activo. Pide tu cita por WhatsApp."),
 ],
},
"plasma-pen": {
 "intro": "El Plasma Pen permite tratar el párpado, las manchas y las pequeñas verrugas sin cirugía. Aquí te contamos cómo funciona, cómo es la recuperación día a día y qué cuidados son imprescindibles.",
 "bloques": [
  ("Cómo actúa el plasma", "El dispositivo genera un pequeño arco de plasma que, sin llegar a tocar la piel, aplica calor en puntos muy concretos. En ese punto la piel se contrae al momento, y en las semanas siguientes produce colágeno nuevo y se sigue tensando. Por eso el resultado del párpado mejora durante semanas después de la sesión."),
  ("Párpado caído sin cirugía", "Con los años, la piel del párpado superior pierde firmeza y puede caer sobre el ojo, haciendo la mirada más cansada. Con el Plasma Pen trabajamos el exceso de piel del párpado para tensarlo y abrir la mirada, sin bisturí ni puntos. En tu diagnóstico valoramos si tu caso es adecuado para este tratamiento."),
  ("La recuperación, día a día", "Tras la sesión salen pequeñas costritas en los puntos tratados. Es una parte normal del proceso: protegen la piel mientras se regenera y se caen solas en unos siete a diez días. Es importante no arrancarlas, no maquillar la zona hasta que caigan y mantenerla limpia. En el párpado puede haber algo de hinchazón los primeros días."),
  ("Sol y protección, imprescindibles", "Después de que caigan las costritas, la piel nueva es muy sensible al sol. Usa protección solar alta durante las semanas siguientes para evitar que salgan manchas. Por eso muchas clientas prefieren hacerse este tratamiento en los meses con menos sol."),
 ],
 "faqs": [
  ("¿Para quién no está recomendado?", "No se recomienda en embarazo, con tendencia a cicatrices queloides, con la piel bronceada, con infecciones o herpes activo en la zona, ni si tienes problemas de cicatrización. En pieles oscuras lo valoramos con especial cuidado."),
  ("¿Puedo quitar varias verrugas en la misma sesión?", "Sí, normalmente podemos tratar varias pequeñas verrugas o manchas en una misma sesión. El precio depende de cuántas sean y de su tamaño, desde 10 €. Te lo decimos antes de empezar."),
  ("¿Dónde hacerme Plasma Pen en Huelva?", f"Lo realizamos {UBI}. Escríbenos por WhatsApp y valoramos tu caso."),
 ],
},
"limpieza-saori": {
 "intro": "La limpieza Saori es nuestra limpieza facial de referencia y el mejor punto de partida para conocer tu piel. Te contamos qué incluye, por qué una limpieza profesional marca la diferencia y cómo mantener la piel después.",
 "bloques": [
  ("Por qué una limpieza profesional", "En casa limpiamos la superficie, pero con el tiempo se acumulan células muertas, sebo y restos de contaminación y maquillaje dentro del poro. La piel se ve apagada, el poro se marca y los productos que usas no penetran igual. Una limpieza profesional retira lo que la rutina diaria no alcanza y devuelve a la piel su luz y su capacidad de absorción."),
  ("Qué incluye la limpieza Saori", "Empezamos con el diagnóstico de tu piel, que va incluido. Después preparamos la piel, retiramos impurezas y células muertas con maniobras suaves y respetuosas, y terminamos con hidratación adaptada a tu tipo de piel. La limpieza cuesta 58 €, y si quieres un acabado aún más pulido puedes añadir la punta de diamante por 15 € más."),
  ("Para qué pieles es", "Está pensada para todos los tipos de piel, también las sensibles, porque adaptamos cada maniobra a cómo responde tu piel. Si tu piel es muy grasa o con mucho poro, puede que te recomendemos la limpieza Zensy, con ultrasonidos; y si necesita un extra de agua, la Hidrafacial."),
  ("Después de la limpieza", "La piel queda limpia, luminosa y receptiva. Ese día evita el maquillaje y el sol directo para dejarla respirar. En casa, mantén una limpieza suave mañana y noche, hidrátala y usa protección solar a diario. Te recomendamos la rutina concreta que mejor encaja con tu piel."),
 ],
 "faqs": [
  ("¿Es buena idea hacerla antes de un evento?", "Sí, pero con margen: hazla dos o tres días antes para que cualquier rojez desaparezca y llegues con la piel en su mejor momento."),
  ("¿Qué diferencia hay entre la limpieza Saori y la Zensy?", "La Saori se basa en maniobras manuales suaves y es ideal para todo tipo de piel. La Zensy añade ultrasonidos para trabajar más a fondo el poro y el sebo, y está especialmente indicada para pieles mixtas o grasas."),
  ("¿Dónde hacerme una limpieza facial en Huelva?", f"La realizamos {UBI}. Pide tu limpieza con diagnóstico incluido por WhatsApp."),
 ],
},
"diatermia": {
 "intro": "La diatermia trabaja con calor profundo para mejorar la calidad de los tejidos del rostro y del cuerpo. Te explicamos cómo funciona, en qué casos ayuda, cómo se combina con otros tratamientos y para quién no está indicada.",
 "bloques": [
  ("Cómo funciona el calor profundo", "La diatermia genera calor dentro del tejido, no solo en la superficie de la piel. Ese calor aumenta la circulación, mejora la oxigenación y ayuda al drenaje de líquidos. En el rostro estimula la regeneración de la piel; en el cuerpo, mejora la salud del tejido y lo prepara para responder mejor a otros tratamientos."),
  ("En el rostro", "Aplicada en la cara, la diatermia ayuda a que la piel recupere firmeza y luminosidad de forma progresiva. El calor activa la producción de colágeno y mejora la circulación, así que la piel se ve más jugosa y descansada. Es una sesión muy agradable, con una sensación de calor envolvente."),
  ("En el cuerpo y en el lipedema", "En el cuerpo usamos la diatermia para trabajar zonas con retención de líquidos, flacidez o un tejido de peor calidad. En casos de lipedema actúa como tratamiento complementario: no sustituye el seguimiento médico, pero muchas clientas notan alivio y bienestar en las piernas."),
  ("Para quién no es", "No se recomienda en embarazo, con marcapasos u otros dispositivos electrónicos implantados, con prótesis o implantes metálicos en la zona, con fiebre, infecciones o problemas de circulación graves. Si tienes cualquier duda médica, cuéntanoslo en el diagnóstico."),
 ],
 "faqs": [
  ("¿Qué se siente durante la sesión?", "Una sensación de calor profundo y agradable. Regulamos la intensidad en todo momento para que estés cómoda."),
  ("¿Con qué tratamientos combina mejor?", "Combina muy bien con tratamientos faciales con activos, con el HIFU y con tratamientos corporales, porque prepara el tejido y potencia sus resultados. Lo planificamos contigo en tu diagnóstico."),
  ("¿Dónde hacerme diatermia en Huelva?", f"La realizamos {UBI}. Escríbenos por WhatsApp y te damos cita."),
 ],
},
"ipl": {
 "intro": "La IPL facial es una de las formas más eficaces de unificar el tono de la piel. Te contamos qué problemas trata, cómo prepararte, qué cuidados seguir y por qué la época del año importa.",
 "bloques": [
  ("Cómo actúa la luz pulsada en la piel", "La IPL emite destellos de luz que son absorbidos por los pigmentos de la piel: la melanina de las manchas y la hemoglobina de los pequeños vasos que causan las rojeces. Esa luz se transforma en calor y actúa sobre ellos de forma selectiva, sin dañar la piel que los rodea. Además estimula el colágeno, así que la piel gana luz y uniformidad."),
  ("Qué problemas trabaja", "Con la IPL facial mejoramos las manchas solares y de la edad, las rojeces y pequeños vasitos, el acné y las marcas que deja, el poro dilatado y el tono apagado. También tratamos el acné en la espalda y las manchas en las axilas. Cada protocolo se ajusta a tu tipo de piel y a lo que quieres mejorar."),
  ("Antes y después de la sesión", "Llega sin bronceado y sin haber tomado el sol en las semanas previas, y avísanos si tomas medicamentos que aumenten la sensibilidad al sol. Después de la sesión, las manchas pueden oscurecerse unos días antes de aclararse: es normal. Hidrata la piel, evita el sol directo y usa protección solar alta a diario."),
  ("La mejor época para empezar", "Como la piel no debe estar bronceada, la IPL se disfruta especialmente en otoño, invierno y primavera. Si empiezas en esos meses, llegas al verano con el tono ya más uniforme, y luego basta con cuidar la protección solar para mantenerlo."),
 ],
 "faqs": [
  ("¿Para quién no está recomendada la IPL?", "No se recomienda en embarazo, con la piel bronceada, si tomas medicamentos fotosensibilizantes, con infecciones o herpes activo en la zona, ni sobre tatuajes. Lo valoramos contigo en el diagnóstico."),
  ("¿La IPL facial tiene algo que ver con la depilación IPL?", "Usan la misma tecnología de luz pulsada, pero con filtros y parámetros distintos. La IPL facial busca unificar el tono y mejorar la piel; la depilación IPL actúa sobre el vello."),
  ("¿Dónde hacerme IPL facial en Huelva?", f"La realizamos {UBI}. Los tratamientos van desde 45 €. Pide tu cita por WhatsApp."),
 ],
},
"radiofrecuencia-fraccionada": {
 "intro": "La radiofrecuencia fraccionada es nuestro tratamiento de referencia para las marcas de acné y la textura irregular. Te explicamos cómo funciona, qué resultados esperar y cómo cuidar la piel durante el proceso.",
 "bloques": [
  ("Por qué es fraccionada", "En lugar de calentar toda la superficie a la vez, la energía de radiofrecuencia se aplica en pequeños puntos, dejando piel sana entre ellos. Esa piel intacta acelera la recuperación, y los puntos tratados se regeneran fabricando colágeno nuevo. Así conseguimos un efecto profundo con una recuperación más rápida que otros tratamientos intensivos."),
  ("Marcas y cicatrices de acné", "El acné puede dejar hundimientos, poros abiertos y una textura irregular que no mejora con cremas. La radiofrecuencia fraccionada trabaja en profundidad para rellenar poco a poco esas marcas con colágeno nuevo y alisar la superficie. Es un proceso progresivo: la piel sigue mejorando durante semanas después de cada sesión."),
  ("Firmeza y arrugas", "Además de las marcas, el colágeno nuevo devuelve firmeza a la piel, suaviza las arrugas finas y cierra el poro. Por eso también es una muy buena opción para rejuvenecer el rostro y para mejorar la calidad de la piel en el cuerpo."),
  ("Cuidados y contraindicaciones", "Después de la sesión la piel queda enrojecida y puede notarse caliente o con pequeños puntitos, que desaparecen en pocos días. Evita el maquillaje y el sol directo esos días, no uses exfoliantes y aplica protección solar alta. No se recomienda en embarazo, con marcapasos o implantes metálicos en la zona, con acné muy activo o infecciones, ni con tendencia a queloides."),
 ],
 "faqs": [
  ("¿Cuándo se notan los resultados?", "La piel mejora de forma progresiva: tras cada sesión el colágeno se sigue formando durante semanas. Lo habitual es ver un cambio claro tras completar el plan de sesiones que te proponemos en el diagnóstico."),
  ("¿Puedo hacerla si todavía me sale algún grano?", "Si el acné está muy activo o inflamado, primero lo calmamos con otros tratamientos, como la IPL o una limpieza. Cuando la piel esté más estable, trabajamos las marcas con radiofrecuencia."),
  ("¿Dónde hacerme radiofrecuencia fraccionada en Huelva?", f"La realizamos {UBI}. Escríbenos por WhatsApp y valoramos tu piel."),
 ],
},
}
