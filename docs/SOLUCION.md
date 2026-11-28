---
pagetitle: "Danchi Tsuma no Yuuwaku — Guía y solución"
---

# Danchi Tsuma no Yuuwaku (Koei, 1986) — Guía y solución

*araubi, con Claude · 7-11-2026 · para la traducción al castellano (`DanchiTsuma_ES.cas`). Texto bajo licencia CC BY-NC-SA 4.0. El juego es de Koei; de él, esta guía solo lleva las capturas.*

Este juego no tiene un camino fijo: al empezar se barajan los inquilinos de los 49 pisos, los objetos del suelo y el sitio de los matones, así que cada partida es distinta. Por eso esto es una **guía de estrategia** con las reglas exactas sacadas del listado BASIC, más una **partida de ejemplo completa** jugada en openMSX solo con el teclado.

## 1. El objetivo

Eres un vendedor de preservativos a domicilio. Tienes de 9:00 a 17:00 para colocar el **cupo del día** («Gomas» en el marcador) puerta por puerta en un bloque de pisos de 7 plantas.

La partida acaba de cinco maneras:

| Final | Cuándo |
|---|---|
| **¡Todo vendido, enhorabuena!** | Gomas llega a 0 o menos. Es el que buscas. |
| Se acabó el tiempo | El reloj llega a las 17:01. |
| Sin vigor: no puedes seguir | Vigor a 0. |
| Sin mente: no puedes seguir | Mente a 0. |
| Caída mortal | Pulsar ESPACIO («Salir») en la escalera de cualquier planta que no sea la 1.ª: te tiras por la ventana. |

Al final sale el **balance del día** y los puntos:

> **puntos = (dinero final − dinero inicial) × 100 ÷ cupo** (con el dinero en centenas de yen)

| Puntos | Veredicto del jefe |
|---|---|
| 1000 o más | «¡Bravo! Mañana ya eres subjefe de sección» |
| 800-999, 600-799, 400-599, 200-399, menos de 200 | Broncas cada vez más gordas (en el original, en distintos dialectos) |

Lo que cuenta es **lo que ganas por cada goma del cupo**, no cuántas vendas: un cupo pequeño y ventas caras dan más puntos.

## 2. Carga

- MSX1 con 32 KB o más. En la cinta: `CLOAD` y `RUN` (o `RUN"CAS:"`).
- En un MSX con disquetera, arranca con **SHIFT** pulsado para que el disco no se coma la memoria (probado en el Sony HB-F900).

## 3. La ruleta del principio

**CR** es la tecla RETURN del MSX (en openMSX, la tecla Intro del PC). El juego la llama así en todas sus pantallas.

Salen seis contadores que giran; cada **ESPACIO** para uno. Al terminar, **CR** acepta y **ESPACIO** vuelve a empezar (puedes repetir cuantas veces quieras, gratis).

| Valor | Rango | Qué te conviene |
|---|---|---|
| 1 Tu vigor | 100-150 | **Alto.** Cada paso, llamada o golpe lo gasta. |
| 2 Tu mente | 70-120 | **Alta.** Se pierde con errores y saludos. |
| 3 Tus ahorros | 10.000-50.000 yen | Da igual para los puntos (cuenta la ganancia). Algo de colchón ayuda si toca pagar. |
| 4 Cupo de hoy | 100-200 | **Bajo.** Menos ventas para acabar y más puntos por yen ganado. |
| 5 Tu ardor | 30-50 | Medio-alto: hace falta ardor para la orden 8 («Sexo»), pero a 120 se dispara solo. |
| 6 Fuerza matón | 1-5 | **Baja.** Los matones tienen 20+10·fuerza de vida y te quitan 5+fuerza de vigor por turno. |

Truco: los contadores avanzan a saltos (de 10 en 10 en vigor, mente y cupo; de 5 en 5 en ahorros y ardor; de 1 en 1 en la fuerza) y al parar se suma un poco al azar. Pulsa ESPACIO un salto antes del valor que quieres. Si sale mal, ESPACIO al final y otra vez.

## 4. La pantalla y las teclas

![Pasillo del 1.er piso al empezar](img/juego.png){width=55%}

A la izquierda: hora, planta y tus cinco valores (Vigor, Mente, Yen en miles con un decimal, Gomas que quedan y Ardor, que se pone verde a 80 y rojo a 100). Arriba a la derecha, el **plano de la planta**: la flecha eres tú y los números son las puertas.

| Tecla | Orden |
|---|---|
| ↑ | Avanzar una casilla |
| ↓ | Dar media vuelta |
| ← / → | Girar a la izquierda / derecha |
| 0 | Subir (en la escalera) |
| 1 | Bajar (en la escalera) |
| 2 | Llamar a la puerta |
| 3 | Saludar («Hola») |
| 4 | Abrir |
| 5 | Vender |
| 6 | Recoger un objeto del suelo |
| 7 | Pegar |
| 8 | Sexo |
| 9 | Pagar |
| ESPACIO | Salir (solo en la escalera del 1.er piso: máquina expendedora) |
| CR | Repite la lista de órdenes |

Una orden que no viene a cuento contesta «¡Tonto!» o «¡Idiota!» y quita mente (2 a 5 puntos). Chocar contra una pared quita 5 de mente y 2 de vigor.

## 5. El bloque

Cada planta es un pasillo de tres casillas de fondo. Empiezas en la casilla 1, junto a la **escalera** (detrás de ti), mirando hacia el fondo.

```
            [4]            <- puerta del fondo (en el 3.er piso es el W.C.)
     [3]   casilla 3   [5]
     [2]   casilla 2   [6]
     [1]   casilla 1   [7]
           escalera
```

- Para cada puerta: ponte en su casilla y gira hacia ella (← para 1, 2, 3; → para 7, 6, 5). La 4 se abre desde la casilla 3 mirando al fondo.
- Para cambiar de planta: vuelve a la casilla 1, da media vuelta (mirando a la escalera) y pulsa **0** (subir) o **1** (bajar). Cuesta 1 de vigor y casi nada de tiempo.
- El número de la puerta que tienes delante se ve en ella (planta·100+puerta, p. ej. 305).

## 6. Cómo entrar en una casa

1. **Llamar (2)** hasta que contesten («¿Quién es?», «¡Voy!»...). Cada puerta pide de 1 a 4 llamadas. Si a la 4.ª nadie contesta, **no hay nadie**: sigue.
2. **Saludar (3)** hasta que diga «Pase, por favor» o «Pasa, si quieres». También de 1 a 4 veces (1 de mente cada vez).
3. **Abrir (4)**: entras.

No gires entre medias: al girar se pierde la cuenta de llamadas y saludos. Llamar al W.C. quita 3 de mente.

Dentro sale la inquilina con su ficha (**Tipo** = físico, **Edad**): ama de casa, oficinista, universitaria, azafata o masajista. Al entrar por primera vez el ardor suele subir 5 o 10.

**Peligros que no se ven desde fuera:**

- **El travelo** («¡Hola! ♥ Te esperaba»): te deja con **un cuarto del vigor** y te echa. Por eso conviene ir siempre con vigor de sobra.
- **El fantasma y el macarra** dentro de una casa: no te van a comprar; pulsa 5 y te echan sin más.

## 7. Vender (5)

Dentro de la casa pulsa **5**. Puede pasar:

- «¡Si ya te he comprado!»: ya le vendiste antes.
- «¡No lo quiero!», «Váyase, por favor»: no compra (el 30 % de las inquilinas). **Pero sí acepta la orden 8**, mira el apartado 9.
- «Barato, sí. ¿Cuánto?» o «¿Me haces precio?»: **regateo**.
- «Te esperaba, ¡corre!» o «Sírvete, por favor»: **invitación** (apartado 8).

### El regateo

Escribe un precio por goma (en yenes) y pulsa CR. Ella tiene un tope secreto, **al azar entre 300 y 1.000**: si pides **menos** que su tope, compra una docena. Si no, protesta y te deja un segundo intento; si fallas también, «Mejor no lo compro».

- Ganas **precio × 12 yenes** y el cupo baja 12.
- Mejor jugada de media (calculada sobre el azar del juego): **700 y, si no, 350**. Saca unos **5.700 yenes por venta** de media; 350 casi siempre entra (93 %).
- Por debajo de 300 compra siempre, pero ganas poco.
- Cada venta adelanta el reloj 10 minutos.

## 8. La invitación y la curva de placer

Si te invita sale tu **ángulo** (físico de ella + (40 − edad)·3). CR acepta; ESPACIO, no.

- Si el ángulo es **menor de 90**, pregunta «¿Gastas vigor y mente?». CR y escribe cuánto: cada punto de vigor suma 5 y cada punto de mente suma 4. **Pon de una vez lo que falte hasta 90**: cada vuelta cuesta 10 de ardor y una goma.
- Cada intento gasta 10 de ardor y una goma, y luego viene la **curva de placer**.


### La curva de placer

Arriba a la derecha se dibuja la gráfica **«Placer»**, de izquierda a derecha y paso a paso: la línea **roja** es ella (sube, hace una **cresta** y baja) y la **azul celeste** eres tú. La cresta roja cae cada vez en un sitio algo distinto (entre el paso 28 y el 33). Cada pulsación de **CR** multiplica tu nivel por 1,14; sin pulsar sube muy poco. Cuando tu nivel llega a 47 hay **clímax** y se acaba.

Puntos = 100 − 5 por cada paso de distancia entre tu clímax y la cresta roja − 3 por cada punto que tu nivel final se aleje de 43 (y −5 más si entraste con la orden 8).

La curva **no depende del ángulo, del vigor ni de la mente**: eso solo decide si te deja entrar en ella. Solo cuenta cuántas veces pulsas CR y cuándo. El juego lee **una pulsación por paso** y guarda las que tecleas de más para los pasos siguientes.

Lo delicado es el número de pulsaciones del principio. Con **23 o más**, el clímax llega solo hacia el paso 22, mucho antes de la cresta, y la curva se te viene abajo. Basta una pulsación de más (contar mal, o dejar el dedo apretado y que la tecla se repita) para pasarse. Por eso conviene quedarse corto y rematar en la cresta:

| Pulsaciones al principio | Pulsaciones en la cresta | Puntos (invitación) | Con la orden 8 |
|---|---|---|---|
| 22 | 1 | 88-91 | 83-86 |
| **21 (recomendado)** | **2 seguidas** | **86-89** | **81-84** |
| 20 | 3 seguidas | 81-84 | 76-79 (no llega) |
| 23 o más | — | clímax antes de tiempo | |

1. Nada más salir «¡¡Pulsa la tecla CR!!», **pulsa CR 21 veces**, toques cortos y contándolos.
2. Para y **espera** mientras la línea roja sigue subiendo.
3. Cuando la roja **deja de subir** (en lo alto de la cresta), **pulsa CR dos veces seguidas**. Con 80 o más te compra.

![Final de la curva: la roja hace la cresta y la azul (tú) llega justo ahí](img/curva.png){width=55%}

| Puntos | Resultado |
|---|---|
| 80 o más | «Compro a precio fijo»: **12.000 yenes** y el cupo baja 12. Ya no te comprará más. |
| 40-79 | «¡Bravo! Arginina Z»: +10 de vigor y +10 de ardor, pero no vende. |
| menos de 40 | «¡No es gratis, eh!»: **te cobra 10.000-30.000 yenes**. |

## 9. La orden 8 (Sexo)

Dentro de cualquier casa (también con las que no compran), **8** lleva directamente a la curva, con estas diferencias:

- Necesita ardor mayor que 0.
- **30 %** de las veces: «¡Qué guarro! ¡Toma!», patada (−5 de mente, −4 de vigor) y a la calle.
- Si sale bien: −10 de vigor, 20 de ardor y 2 gomas, 10 minutos, y **5 puntos menos** en la curva.
- También cuenta el ángulo: si es menor de 90, te pide vigor y mente como en la invitación.
- Con **120 de ardor** o más, al pulsar 5 se dispara sola («¡No aguanto más! ¡Orden 8 activada!») y con la nota **dividida entre 2,2**: casi seguro te cobran. Vigila el ardor (el W.C. lo baja).

Si dominas la curva compensa: **12.000 yenes por casa** frente a los 5.700 de media del regateo, y sirve con las que no compran. Si no, mejor vender con 5.

## 10. Los matones

En cada planta hay un matón (travelo, fantasma o macarra) **entre dos casillas del pasillo** (o junto a la escalera). Cuando estás al lado **no puedes avanzar ni subir o bajar**, y cada turno que estás de cara te quita **5 + fuerza** de vigor.

- **Pegar (7)**, de cara a él: le quitas 5-15 de vida (20-30 con arma) y te cuesta 2 de vigor. Tiene 20 + 10·fuerza de vida. Al tumbarlo **te quedas su dinero** (1.000-3.100 yenes) y desaparece.
- **Pagar (9)**: te cuesta 10.000 yenes más ese mismo dinero (11.000-13.100) y se aparta.

**Cómo saber que hay un matón:** si pulsas ↑ y **no avanzas** (y el vigor baja 2), tienes un matón al lado aunque no lo veas, sobre todo si está **detrás de ti, junto a la escalera**. Puede pasar ya en el 1.er piso nada más empezar. Da media vuelta (↓) o gira hasta verlo de frente y pulsa 7.

**Pégale siempre**: con fuerza 1-2 caen en 3-5 golpes y salen a cuenta. Si te frena al llegar a una planta, gira hasta tenerlo de frente (↓ si está junto a la escalera) y pulsa 7 hasta que se vaya.

Pegar a una inquilina solo trae «¡A una pobre mujer!» y −5 de mente.

## 11. La máquina expendedora

En la **escalera del 1.er piso**, de cara a ella, pulsa **ESPACIO**. Pulsa el número del producto; **CR** pasa a la segunda página y otra vez CR sale. Cada compra son **15 minutos** y te devuelve al pasillo; para comprar otra cosa, media vuelta y ESPACIO otra vez. Si sale «Agotado», elige otra cosa.

Precios en yenes; entre corchetes, la probabilidad de que esté agotado.

| Tecla | 1.ª página | Precio | Efecto | | Tecla | 2.ª página | Precio | Efecto |
|---|---|---|---|---|---|---|---|---|
| 1 | Pan [20 %] | 700 | Vigor +5 | | 1 | Playboy | 700 | Vigor +2, mente −5 |
| 2 | Burger [10 %] | 900 | Vigor +10 | | 2 | Heibon | 700 | Mente −5 |
| 3 | Zumo [10 %] | 600 | Vigor +5 | | 3 | Focus | 700 | Mente −5 |
| 4 | Leche [30 %] | 600 | Vigor +10 | | 4 | ASCII | 500 | Mente +20 |
| 5 | Gyozas [50 %] | 500 | Vigor +10, mente −5, ardor +10 | | 5 | I/O | 500 | Mente +20 |
| 6 | **Barrita** [30 %] | 500 | **Vigor +40** | | 6 | LOGiN | 500 | Mente +10 |
| 7 | Magazine | 500 | Mente +5 | | 7 | Revista X [50 %] | 1.100 | Vigor +5, mente −7, ardor +10 |
| 8 | Sunday | 500 | Mente +5 | | 8 | Hardcore [50 %] | 3.500 | Vigor +15, mente −10, ardor +20 |
| 9 | Jump | 500 | Mente +5 | | 9 | Víbora [50 %] | 10.500 | Vigor +40, ardor +30 |
| 0 | Animec [10 %] | 500 | Mente +10 | | 0 | Tritón [50 %] | 8.500 | Vigor +30, ardor +30 |

Lo mejor: **Barrita** (6) para el vigor y **ASCII / I/O** (2.ª página, 4 y 5) para la mente; las revistas de ordenadores son las que más «mente» dan, un guiño de Koei. Vigor y mente no tienen tope: llénate al principio, porque subir y bajar es barato.

## 12. Objetos del suelo y otros detalles

- Si al mirar por el pasillo ves algo en el suelo, ponte delante y pulsa **6**. Hay dos armas (mejoran los golpes contra los matones), comida, revistas, dinero y algún objeto que sube el ardor. Pulsar 6 sin nada delante quita 5 de mente.
- **W.C.** (la puerta del fondo del 3.er piso): se abre directamente con **4**, sin llamar. «¡Alivio!»: **−30 de ardor**. Úsalo si te acercas a 120.
- Cada acción cuesta algo de reloj: un paso o giro, segundos; llamar y saludar, casi nada; cada venta o curva, 10 minutos; cada compra en la máquina, 15. Hay tiempo de sobra para recorrer todo el bloque.

## 13. Estrategia resumida

1. Ruleta: vigor y mente altos, **cupo bajo**, **fuerza de matón 1**.
2. Antes de subir: dos o tres **Barritas** en la máquina (ESPACIO en la escalera del 1.er piso).
3. Recorre las plantas de abajo arriba. En cada casilla: puerta izquierda, puerta derecha; en la casilla 3, también la del fondo.
4. En cada puerta: 2 hasta que contesten (máximo 4), 3 hasta «Pase» (máximo 4), 4.
5. Dentro: **5**. Regateo: **700 y luego 350**. Invitación: acepta y haz la curva (21 al principio + 2 en la cresta).
6. Si dominas la curva: **8** en las casas que no compran, o en todas, mientras el ardor esté entre 20 y 110.
7. Matones: **7** de frente hasta tumbarlos.
8. Si el vigor baja de 60, baja a la máquina; si el ardor pasa de 100, al W.C. del 3.er piso.

## 14. Partida de ejemplo (comprobada en openMSX)

Una partida real en openMSX, jugada solo con el teclado. Los inquilinos salen distintos en cada partida, pero sirve para ver el ritmo.

**Ruleta:** vigor 143, mente 112, ahorros 50.000, cupo 113, ardor 35, fuerza de matón 2.

![La ruleta](img/ruleta.png){width=46%} ![Máquina expendedora](img/maquina.png){width=46%}

**9:00, 1.er piso.** Media vuelta y ESPACIO: dos Barritas (6) seguidas. Vigor 223 a las 9:30.

- **101**: dos llamadas, tres saludos y dentro. Regateo: 700 → «Vale, me lo quedo». **+8.400 yen**.
- 107 travelo, 106 macarra y 103 travelo (el programa que jugaba sabía quién había detrás de cada puerta y se las saltó; tú no puedes saberlo). 102 y 105: nadie contesta a la 4.ª llamada.
- El matón de la planta (un macarra) cortaba el paso en la casilla 3: cinco golpes con 7 y **+1.400 yen** de su cartera.
- 104 (la del fondo): no compra.

![Llamando a la 101](img/puerta.png){width=46%} ![Dentro de la 101](img/cuarto.png){width=46%}

**2.º piso.** Nada más subir, un fantasma junto a la escalera: media vuelta, cinco golpes, **+2.300**.

- **202**: 700 no («Tan caro no lo quiero»), 350 sí: **+4.200**.
- **203**: orden 8, con la curva bien hecha: **86 puntos** («Compro a precio fijo»), **+12.000** y 14 gomas menos.
- **205**: 700, **+8.400**. 201 vacía, 207 y 204 no compran.

![El macarra del 1.er piso](img/macarra.png){width=46%} ![El fantasma del 2.º](img/fantasma.png){width=46%}

**3.er piso** (10:23). Matón entre las casillas 1 y 2: cuatro golpes, **+2.300**.

- **301**: orden 8, clímax justo en la cresta: **+12.000**.
- **307**: **+8.400**. **302** y **303**: 350 cada una, **+4.200** y **+4.200**. 306 y 305 no compran.

![La curva al final: la azul llega a la cresta roja](img/curva.png){width=46%} ![Nota de la curva](img/curva_nota.png){width=46%}

**4.º piso** (11:10). Otro matón junto a la escalera: cinco golpes, **+2.400**. El vigor está en 46: bajada al 1.º (1 de vigor por planta), dos Barritas y vuelta arriba con 120 a las 11:44.

- **401**: 700, **+8.400**. Quedan **1** goma de cupo.
- 402 no compra. **406**: su tope era 347 yenes y ni 350 entró: no compra.
- **403**: al entrar el ardor pasa a 125 y salta sola la orden 8 («¡No aguanto más!»). La curva sale bien, pero la nota se divide entre 2,2 y **te cobra 17.200 yen**. Eso sí, la goma gastada deja el cupo a 0.

![Final](img/final.png){width=46%} ![Otra clienta](img/cuarto2.png){width=46%}

**12:08: «¡Todo vendido!».** Balance: cupo 113, vendidas 113, dinero inicial 50.000, final 109.400. **525 puntos.**

La lección: con el ardor en 105-115 había que pasar por el **W.C. del 3.er piso** (−30) antes de seguir. Sin el cobro de la 403 la partida habría rondado los 680 puntos (en otra partida de prueba igual, terminada con «Arginina Z» en vez de cobro, salieron 677). Para pasar de 1.000 hace falta un cupo bajo y muchas casas con la orden 8 bien hecha (12.000 yen cada una).


## 15. Cómo se ha comprobado

Todas las reglas salen del listado BASIC del juego (ver [ANALISIS.md](ANALISIS.md) y el listado comentado que genera `tools/comenta.py`). La partida de ejemplo (`solucion/bot.py`) se jugó en openMSX 19.1 (Sony HB-11 y la traducción en cinta) **solo pulsando teclas**: un programa leía la memoria para decidir (por eso sabía qué puertas evitar), pero nunca escribió en ella. Las capturas son de esa partida. El matón, la máquina, el regateo, la invitación, la orden 8 con la curva y el final «¡Todo vendido!» salieron como se describe aquí.
