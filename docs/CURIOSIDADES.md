# Danchi Tsuma no Yuuwaku — curiosidades

araubi, con Claude · 7-11-2026

1. **Una línea que no se puede teclear.** La primera línea es la 65535 (el máximo que se puede teclear es 65529). Lo primero que hace es `POKE&H8003,10:POKE&H8004,0`, que la renumera como línea 10. Es un truco para despistar al que haga LIST.
2. **CTRL+STOP anulado y autoborrado.** `ON STOP GOSUB 6000:STOP ON`, y la línea 6000 solo tiene RETURN. Al decir que no quieres jugar otra vez, el juego hace `NEW` y se borra de la memoria.
3. **Una cabecera que no cuadra.** MSXGRP dice cargarse en BED0h, pero el juego lo carga con `BLOAD ,&H2000` en DED0h, que es donde funciona.
4. **«Pasolini cut».** Durante las escenas íntimas aparece un rótulo amarillo «パソリン カット» que tapa el retrato. Probablemente es un guiño a los cortes de censura de las películas de Pasolini en Japón. En la traducción pone «CENSURADO».
5. **El váter de la 3ª planta.** En la puerta 3-0-5 pone «W.C». Si la abres, entras directamente en un «放出!» (desahogo) que baja 30 de ardor: «¡Aah, qué a gusto!».
6. **Salir por la ventana.** Si usas «salir» en cualquier planta que no sea la 1ª, el final es «墜落死» (muerte por caída).
7. **Máquina de venta muy de 1985.** Vende pan, hamburguesa, zumo, leche, gyozas, CalorieMate, las revistas Magazine, Sunday, Jump y Animec, y en la segunda página Playboy, Heibon Punch, Focus, ASCII, I/O, LOGiN, «ビニ本» y «裏本» (porno), víbora ahumada y tritón asado (afrodisíacos). Los sprites incluyen los logotipos de ASCII, I/O, Mycom, Oh!PC, Oh!MZ y Oh!FM.
8. **Fallo: la puntuación total no se ve.** En el balance final, la línea «総合得点» usa `PRINTUSING` sin `#1`, así que se escribe en la pantalla de texto y en SCREEN 2 no aparece. La traducción lo arregla.
9. **Fallo: una probabilidad que nunca se da.** En 2710, para un tipo de inquilina se compara `TR=.15` en vez de `TR<=.15`, así que esa rama no ocurre casi nunca.
10. **Fallo: precios de la máquina.** En 2185 hay `(I=5ORI=0ORI>10ORI<17ORI>5ORI<10)`, que siempre es cierto: todas las compras cuestan 500 yenes de más.
11. **Código muerto.** Las líneas 3550-3555 iban a rotular el tipo de inquilina («ニュー・ハーフ», «オバケ», «チンピラ», «ホステス», «女子大生», «トルコ嬢», «OL», «団地妻»), pero nadie salta allí. Lo mismo pasa con 1821 y 3750. Además, 4090 hace `LOCATE`+`PRINT` en SCREEN 2, que no se ve.
12. **Textos que se salían.** Varias frases japonesas no caben en la línea, como «¥ 15000 ダシテモラウワ。» o los veredictos finales, que llegan a los 36 caracteres. La BIOS pasa lo que sobra a la línea siguiente. En la traducción todo está medido para que quepa.
13. **Corazones que son «ü».** El marco de corazones usa el carácter 81h. En un MSX europeo ese código es «ü», así que el original enseña un marco de úes. La traducción dibuja su propio corazón y se ve igual en los dos.
14. **Veredictos en dialecto.** Las seis frases finales imitan acentos regionales (Nagoya, Kansai...). El mejor final dice que mañana te ascienden a «係長補佐代理待遇» (trato de adjunto al subjefe).
15. **Sin desnudos.** Según la Pedia japonesa de la serie, no hay ni un desnudo, y la revista Asocon alabó la jugabilidad. Los nueve retratos van vestidos (`tools/graficos.py` los dibuja a partir de tu cinta).
16. **Serie Strawberry Porno.** Koei la sacó entre 1982 y 1984: Nightlife (1982), Danchizuma no Yuwaku (junio de 1983, PC-88, FM-7, PC-98...) y Oranda Tsuma (1984). Más tarde Koei dejó de incluirla en su historial de ventas.
