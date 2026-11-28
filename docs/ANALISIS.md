# Danchi Tsuma no Yuuwaku (Koei) — análisis del motor (MSX)

araubi, con Claude · 7-11-2026

## La cinta

Solo hay una versión en la biblioteca: `MSX - Games [FERPECT]\Danchi Tsuma no Yuuwaku (1986)(Koei)(JP)[CLOAD].cas` (31.456 bytes, SHA-1 `038e9a56baa747530fb0c44e23838973fc6c4703`). Tiene cuatro ficheros:

| Fichero | Tipo | Tamaño | Qué es |
|---|---|---|---|
| `danchi` | BASIC tokenizado (CLOAD) | 21.012 bytes | Todo el juego |
| `MSXGRP` | binario (BLOAD) | 5.296 bytes | Rutina de dibujo y 12 bloques gráficos |
| `SPRITE` | ASCII (OPEN/INPUT$) | 896 bytes | 28 sprites de 16×16, cada byte con XOR F0h |
| `D` | ASCII (INPUT#) | 3.641 bytes | 45 frases y las tablas del bloque de pisos |

El juego es casi todo **MSX-BASIC**. El único código máquina son unos 85 bytes que copian un bloque de patrones y colores a la VRAM. El dibujo del pasillo se hace con `LINE` y el texto con `PRINT#1` sobre `GRP:`.

## Memoria

- `CLEAR600,&HDECF`: HIMEM en DECFh y 600 bytes de cadenas (las 45 frases ocupan 534).
- `BLOAD"MSXGRP",&H2000` lo deja en DED0h-F37Fh. La cabecera del fichero dice BED0h-D37Fh, pero el código está ensamblado para DED0h: el desplazamiento del BLOAD lo coloca bien.
- Con la partida empezada quedan unos **390 bytes** libres entre las variables (STREND D8B3h) y la pila (SP DA39h). Por eso una traducción no cabía dentro del BASIC.
- En un MSX con disquetera, DED0h-F37Fh pisa la zona de trabajo del disco: hay que arrancar con **SHIFT** pulsado (probado en el HB-F900).

## MSXGRP (desensamblado con `tools/gen_msxgrp_asm.py`, reensambla idéntico)

- DED0h: desplazamiento VRAM; DED2h: tabla de colores (2000h); DED4h: tabla de patrones (0000h); DED6h: puntero al bloque que se dibuja (lo cambia el BASIC con POKE).
- DED8h (USR): lee fila, columna, alto y ancho del bloque y copia patrones y colores fila a fila con la BIOS (`WRTVRM`, byte a byte).
- Bloques: 9 retratos de 3×11 caracteres (24×88 px) en DF30h + 540·(n−1); la tapa de la censura (F22Ch, 6×2) y dos fotogramas de animación (F2F0h y F334h, 2×2). Ver `graficos_retratos.png` y `graficos_extra.png`.

## El mundo

- Un bloque de **7 plantas**. En cada planta, un pasillo de 3×7 casillas: `M(1)` es la x (−1, 0, 1), `M(2)` la profundidad (1-7) y `M(3)` la orientación (0-3). La escalera está en (0,1).
- Hay 6 puertas por planta (`DN`, calculado en 3515). El número que se ve es planta·100+puerta. La puerta 3-0-5 es el **váter**.
- `L(planta,puerta,campo)` guarda cada inquilino: tipo, retrato, físico, llamadas y saludos necesarios para que abra, si compra y edad. Se barajan al empezar (100 cambios de inquilino y 50 de objetos), con semilla `RND(-TIME)`: cada partida es distinta.
- `L(planta,0,*)` es el **matón** de la planta (okama, fantasma o macarra). `DP` dice en qué fila está. Te corta el paso, te quita vigor y hay que pegarle o sobornarlo.
- `LF` son los objetos del suelo: armas (látigo y kárate, para atacar mejor), comida, revistas y dinero.

## Personaje

La ruleta inicial fija el vigor (100-150), la mente (70-120), los ahorros (10.000-50.000 yenes), el cupo de gomas a vender (100-200), el ardor (30-50) y la fuerza de los matones (1-5). El dinero se guarda en centenas de yen y el marcador lo enseña en miles con un decimal («25,0»).

## Órdenes

Cursores para girar y avanzar. Las teclas son: 0 subir, 1 bajar, 2 llamar, 3 saludar, 4 abrir, 5 vender, 6 recoger, 7 atacar, 8 «fuck», 9 pagar (soborno de 10.000 yenes) y ESPACIO salir. Una orden que no viene a cuento da «¡Tonto!» y quita mente. Cada acción gasta minutos de reloj y vigor o mente.

## Venta

1. Hay que llamar y saludar las veces que pide esa puerta y luego abrir.
2. Al vender, el precio que la clienta acepta es aleatorio, entre 300 y 1.000 yenes por docena. Si pides **menos**, compra 12 gomas. Si no, regatea una vez y se niega.
3. Algunas inquilinas te invitan («Ángulo» = físico + (40−edad)·3). Entonces sale el minijuego de la **curva de placer**: hay que pulsar CR en el momento justo. Con 80 puntos o más compra a precio fijo, entre 40 y 79 te regala Arginina Z (+10 de vigor y de ardor) y por debajo de 40 te cobra.
4. Con 120 de ardor o más se dispara sola la orden 8.

## Finales (3400)

Hay cinco: caída mortal (salir en una planta que no sea la 1ª), sin vigor, sin mente, fin del tiempo (17:01) y todo vendido. Al acabar sale un balance y un veredicto según `(dinero ganado)·100/cupo`, con seis frases en dialectos regionales. Después, `NEW`.

## Fuentes

- Listado completo comentado: lo genera `tools/comenta.py` a partir de tu cinta (ida y vuelta byte a byte idéntica con `tools/tokeniza.py`). No se publica porque es el programa original.
- Datos de la serie: [Generation MSX](https://generation-msx.nl/software/koei-co-ltd/the-temptation-of-the-apartment-wife/544), [ストロベリーポルノシリーズ](https://pedia.3rd-in.co.jp/wiki/ストロベリーポルノシリーズ), [Famitsu 10-12-2023](https://www.famitsu.com/news/202312/10327281.html), [List of PC-88 games](https://en.wikipedia.org/wiki/List_of_PC-88_games).
