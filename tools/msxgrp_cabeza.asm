; =====================================================================
;  Danchi Tsuma no Yuuwaku (Koei, 1983/1986) - fichero de cinta "MSXGRP"
;  Desensamblado comentado por araubi (con Claude), 7-11-2026.
;  Cabecera y código comentados; tools/gen_msxgrp_asm.py le añade los dibujos
;  sacados de tu cinta. Reensambla idéntico al bloque de la cinta con pasmo:
;     pasmo MSXGRP.asm MSXGRP.bin
;  El resultado incluye la cabecera BSAVE de 6 bytes tal como está en la cinta.
;  El código original es (c) KOEI. Comentarios: CC BY-NC-SA 4.0.
; =====================================================================
;
;  El BASIC lo carga con  CLEAR600,&HDECF : BLOAD"MSXGRP",&H2000 : DEFUSR=&HDED8
;  La cabecera dice BED0h-D37Fh, pero el código está ensamblado para DED0h:
;  el desplazamiento &H2000 del BLOAD lo coloca donde debe. (Seguramente se
;  grabó con BSAVE desde una máquina o un CLEAR distintos.)
;
;  Uso desde BASIC:  POKE &HDED6,dir AND 255 : POKE &HDED7,dir\256 : A%=USR(0)
;  dibuja en SCREEN 2 el bloque gráfico que empieza en "dir".
;  Formato de bloque: fila, columna, alto, ancho (en caracteres) y luego
;  alto*ancho*8 bytes de patrones y otros tantos de colores, fila a fila.

WRTVRM  equ 004Dh               ; BIOS: escribe A en la VRAM (HL)

        org 0DECAh
        dw 0BED0h,0D37Fh,0BED0h ; cabecera BSAVE: inicio, fin, ejecución

; --- variables (DED0h) ---
DESP:   dw 0                    ; DED0 desplazamiento VRAM = fila*256 + columna*8
TCOL:   dw 2000h                ; DED2 tabla de colores de SCREEN 2
TPAT:   dw 0000h                ; DED4 tabla de patrones de SCREEN 2
PUNTERO: dw RETRATO1            ; DED6 bloque que se va a dibujar (lo cambia el BASIC con POKE)

; --- DED8h: punto de entrada USR ---
DIBUJA: push hl
        push de
        push bc
        ld de,(PUNTERO)
        ld a,(de)               ; fila
        ld h,a
        inc de
        ld a,(de)               ; columna * 8
        rlca
        rlca
        rlca
        ld l,a
        ld (DESP),hl
        inc de
        ld a,(de)               ; C = alto en caracteres (filas de 8 líneas)
        ld c,a
        inc de
        ld a,(de)               ; B = ancho*8 = bytes por fila de caracteres
        rlca
        rlca
        rlca
        ld b,a
        ld hl,(TPAT)            ; DE = tabla de patrones + desplazamiento
        ex de,hl
        ld hl,(DESP)
        add hl,de
        ex de,hl
        ld hl,(PUNTERO)         ; HL = datos (tras los 4 bytes de cabecera)
        inc hl
        inc hl
        inc hl
        inc hl
        push bc
        call COPIA              ; patrones
        push hl                 ; HL ya apunta a los colores
        ld hl,(TCOL)
        ex de,hl
        ld hl,(DESP)
        add hl,de
        ex de,hl
        pop hl
        pop bc
        call COPIA              ; colores
        pop bc
        pop de
        pop hl
        ret

; COPIA: HL = origen en RAM, DE = VRAM, B = bytes por fila, C = filas.
; Cada fila de caracteres de SCREEN 2 ocupa 256 bytes de VRAM (INC D).
; Escribe byte a byte con la BIOS (WRTVRM): lento, pero corto.
COPIA:  push bc
        push de
        ex de,hl
BYTE:  ld a,(de)
        call WRTVRM
        inc hl
        inc de
        djnz BYTE
        ex de,hl
        pop de
        pop bc
        inc d                   ; siguiente fila de caracteres
        dec c
        jr nz,COPIA
        ret
