# Danchi Tsuma no Yuuwaku en castellano — cómo está hecha la traducción

araubi, con Claude · 2026

## Qué hay que saber
- Todos los textos están traducidos: frases, órdenes, marcador, máquina de venta, finales y balance.
- Se ven tildes, ñ, ¿ ¡ y ♥ igual en un MSX japonés que en uno europeo. En el original, los corazones del marco salen como «ü» en los europeos.
- Marcador: «Yen 25,0» son miles de yenes con un decimal, igual que en el original.
- Teclas como en el original: cursores, 0-9 y ESPACIO. CR enseña la lista de órdenes.
- Arreglado: la «PUNTUACIÓN TOTAL» del balance, que el original no enseñaba (PRINT USING sin #1).

## Cómo está hecho
El juego en BASIC solo dejaba unos 390 bytes libres, y el castellano ocupa un 30 % más que el katakana. Por eso:
1. Hay un fichero nuevo en la cinta, `TEXTOS`, que se carga antes que `MSXGRP`. Copia 151 mensajes (2.115 bytes) y 19 glifos propios a la VRAM libre de SCREEN 2 (1BA0h-1FFFh y 3B80h-3FFFh).
2. El BASIC escribe con `Q=USR2(n)` en lugar de `PRINT#1,"…"`. La rutina residente, de 204 bytes en DE00h-DECBh, lee el mensaje de la VRAM y lo pinta con GRPPRT. Para los códigos 80h-92h copia el glifo a un búfer y apunta CGPNT a él mientras lo dibuja.
3. Las 45 frases del fichero `D` ya no van a la RAM (el fichero las lleva vacías), así que `CLEAR600` pasa a `CLEAR150`. Se quitó el código muerto 3550-3555. Resultado: el programa ocupa 19.868 bytes (el original, 21.012) y con la partida empezada quedan unos 1.750 bytes libres.

## Reconstruir
`python3 build.py orig.cas` (ver el README). Hace falta `pasmo` (comprobado con la 0.5.3). Los textos se editan en `traduccion/textos_es.py` y los cambios de línea en el diccionario `MANO` de `traduccion/build.py`. El script avisa si un mensaje no cabe en la VRAM o si la rutina residente pisa MSXGRP. Los textos japoneses y su traducción están en [TEXTOS.md](TEXTOS.md).
