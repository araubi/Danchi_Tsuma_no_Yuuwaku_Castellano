# Danchi Tsuma no Yuuwaku en castellano (MSX1)

Traducción al castellano de **Danchi Tsuma no Yuuwaku** (団地妻の誘惑, «La tentación de las amas de casa del bloque», Koei, 1985) para MSX1, en cinta. Es un juego de estrategia de la serie *Strawberry Porno* de Koei: eres un vendedor de preservativos a domicilio y tienes de 9:00 a 17:00 para colocar el cupo del día, puerta por puerta, en un bloque de pisos de 7 plantas, sorteando matones, gastando vigor y mente, y regateando con las inquilinas. No tiene desnudos: las escenas comprometidas se tapan con un rótulo de «CENSURADO».

Se publica como **parche IPS** para la cinta (`.cas`). No se incluye ninguna cinta: necesitas tu propia copia del juego original.

![Título](images/titulo.png)

## Qué tiene la traducción

* **Todo el texto en castellano**: presentación, ruleta del personaje, órdenes, marcador, frases de las inquilinas y los matones, máquina expendedora, curva de placer, finales, balance del día y los seis veredictos del jefe.
* **Tildes, ñ, ¿, ¡ y ♥ con dibujo propio**, que se ven igual en un MSX japonés que en uno europeo. En el original, el marco de corazones sale como una fila de «ü» en los MSX europeos; en la traducción ya no.
* **Más memoria libre que el original.** El juego en BASIC solo dejaba unos 390 bytes libres y el castellano ocupa más que el katakana. Los 151 mensajes y las letras van ahora en la VRAM libre de SCREEN 2 y una pequeña rutina los pinta. El programa ocupa 19.868 bytes (el original, 21.012) y con la partida empezada quedan unos 1.750 bytes libres.
* **Un fallo arreglado**: la «PUNTUACIÓN TOTAL» del balance, que el original escribía en la pantalla de texto y no se veía.
* **Todos los textos medidos para que quepan.** En el original, varias frases y los veredictos se salían de la línea y la BIOS las partía.

| | |
|---|---|
| ![El perfil del personaje](images/ruleta.png) | ![El pasillo del 1.er piso](images/juego.png) |
| ![Dentro de una casa](images/cuarto.png) | ![La curva de placer](images/curva_nota.png) |
| ![La máquina expendedora](images/maquina.png) | ![¡Todo vendido!](images/final.png) |

## Descargas

En [`releases/`](releases/):

| Fichero | Qué es |
|---|---|
| `DanchiTsuma_ES_v1.0.ips` | Parche IPS. SHA-1 `e80e36574f6b7ef073f4f88b35f904e08cfcf0cb`. |

El parche **solo** vale para esta cinta:

| Cinta | Tamaño | SHA-1 |
|---|---|---|
| `Danchi Tsuma no Yuuwaku (1986)(Koei)(JP)[CLOAD].cas` | 31.456 bytes | `038e9a56baa747530fb0c44e23838973fc6c4703` |
| Resultado tras aplicar el parche | 32.360 bytes | `abdc7ccf632699f7f53bc64b87805890740498b3` |

Para aplicarlo sirve cualquier programa de parches IPS, como [Floating IPS](https://www.smwcentral.net/?p=section&a=details&id=11474) (`flips --apply DanchiTsuma_ES_v1.0.ips original.cas DanchiTsuma_ES.cas`) o Lunar IPS. Comprueba el SHA-1 de la cinta antes y después.

Se ha probado en openMSX con un Sony HB-11 (japonés), un Sony HB-20P (europeo) y un Sony HB-F900 (MSX2), con partidas completas hasta el final y el balance.

## Cómo se carga y se juega

`CLOAD` y `RUN`, como el original. Hace falta un MSX1 de 64 KB. En un MSX con disquetera arranca con **SHIFT** pulsado, porque el juego necesita casi toda la memoria (al original le pasa lo mismo).

Primero sale una ruleta que decide tu vigor, tu mente, tus ahorros, el cupo del día, tu ardor y la fuerza de los matones: cada **ESPACIO** para un contador. Luego te mueves con los cursores y das órdenes con los números: 0 subir, 1 bajar, 2 llamar, 3 saludar, 4 abrir, 5 vender, 6 recoger, 7 pegar, 8 sexo, 9 pagar y ESPACIO salir. **CR** es la tecla RETURN (Intro en el PC) y enseña la lista de órdenes.

La [guía y solución](docs/SOLUCION.md) lo explica todo: cómo entrar en una casa, cómo regatear, la curva de placer, los matones, la máquina expendedora, el W.C. y los finales, con una partida de ejemplo completa y capturas. También está en [PDF](docs/DanchiTsuma_solucion.pdf).

## Cómo se monta

Hace falta **Python 3** y el ensamblador **pasmo** (comprobado con la 0.5.3). Para los gráficos, la partida automática y el PDF, también Pillow, openMSX, pandoc y Playwright. El repositorio no incluye nada de la cinta: el programa original se lee de **tu propia copia**.

```sh
# 1. Copia tu cinta como orig.cas junto a build.py (comprueba el SHA-1 de arriba)
# 2. Monta la cinta traducida
python3 build.py                      # escribe DanchiTsuma_ES.cas (y out/ con lo extraído)
# 3. Crea el parche: da el mismo que el de releases/
python3 tools/ips.py orig.cas DanchiTsuma_ES.cas DanchiTsuma_ES_v1.0.ips
# Otras cosas (después de build.py, que deja en out/extraido lo sacado de tu cinta)
python3 tools/comenta.py out/extraido/DANCHI.txt out/DANCHI_comentado.txt          # listado comentado
python3 tools/gen_msxgrp_asm.py out/extraido/MSXGRP.bin tools/msxgrp_cabeza.asm > out/MSXGRP.asm
python3 tools/graficos.py out/extraido out                                          # retratos y sprites en PNG
python3 solucion/bot.py DanchiTsuma_ES.cas Sony_HB-20P                              # partida automática
python3 solucion/pdf.py                                                             # PDF de la guía
```

## Qué hay en el repositorio

| Carpeta | Contenido |
|---|---|
| `build.py` | Monta la cinta traducida a partir de tu `orig.cas`. |
| `traduccion/` | `build.py` (todos los cambios del BASIC y el montaje de la cinta), `textos_es.py` (los textos en castellano), `glifos.py` (las letras propias) y `asm/textos.asm` (la rutina que pinta los mensajes desde la VRAM). |
| `tools/` | Lectura de CAS, detokenizador y tokenizador de MSX-BASIC, extracción de los ficheros de la cinta, listado comentado, desensamblado de MSXGRP, gráficos y parche IPS. |
| `solucion/` | La partida automática en openMSX (solo con teclas; lee la memoria pero nunca escribe en ella) y el generador del PDF. |
| `docs/` | Guía (también en PDF), análisis técnico, curiosidades, versiones, cómo está hecha la traducción y la tabla de textos. |
| `images/` | Capturas de la traducción. |
| `releases/` | El parche IPS. |

## Documentación

* [Guía y solución](docs/SOLUCION.md), también en [PDF](docs/DanchiTsuma_solucion.pdf).
* [Análisis técnico](docs/ANALISIS.md): la cinta, la memoria, MSXGRP, el mundo, el personaje, las órdenes, la venta y los finales.
* [Curiosidades](docs/CURIOSIDADES.md): la línea 65535 que no se puede teclear, el «Pasolini cut», el váter de la 3.ª planta, la máquina expendedora de 1985, los fallos del original y la serie Strawberry Porno.
* [Versiones](docs/VERSIONES.md): solo se conoce una cinta de MSX.
* [Cómo está hecha la traducción](docs/TRADUCCION.md) y [textos japoneses con su traducción](docs/TEXTOS.md).

Los listados completos del original comentados línea a línea no se publican, porque son el programa original. `tools/comenta.py` y `tools/gen_msxgrp_asm.py` los generan a partir de tu cinta.

## Créditos

* **Danchi Tsuma no Yuuwaku**: Koei (original de 1983 para PC-8801 y FM-7; versión MSX de 1985).
* **Traducción al castellano** (2026): dirección y pruebas, araubi.
* Ingeniería inversa, traducción, código y documentación: desarrollado con Claude (Anthropic).
* Herramientas: openMSX y pasmo.

## Licencia y avisos

* **Código y herramientas propios** (`build.py`, `tools/`, `traduccion/`, `solucion/`): licencia MIT, ver [LICENSE](LICENSE).
* **Traducción, documentación y dibujos propios** (los textos en castellano de `traduccion/`, las letras de `traduccion/glifos.py`, los comentarios de `tools/comenta.py` y `tools/msxgrp_cabeza.asm`, `docs/` y este README): CC BY-NC-SA 4.0, ver [LICENSE-CC](LICENSE-CC).
* **El juego original no está cubierto por estas licencias.** Danchi Tsuma no Yuuwaku, su código, gráficos y textos son de Koei (hoy Koei Tecmo) y sus autores. El parche contiene código BASIC del original, que sigue siendo suyo, y `tools/msxgrp_cabeza.asm` comenta su pequeña rutina de dibujo. Las capturas de `images/` y de la documentación muestran el juego y tampoco están cubiertas.
* Es un homenaje sin ánimo de lucro. No se incluye ninguna cinta, ni la original ni la traducida, ni el listado completo del juego. Si algún titular de derechos lo pide, se retirará.
