; =====================================================================
;  Danchi Tsuma no Yuuwaku - traducción al castellano (araubi + Claude, 2026)
;  Fichero de cinta "TEXTOS": impresora de mensajes guardados en la VRAM.
;  Ensamblar con pasmo (comprobado con la 0.5.3); traduccion/build.py genera textos_datos.asm y textos_blob.asm.
;  Licencia: MIT (código) / CC BY-NC-SA 4.0 (textos de la traducción).
; =====================================================================
;  El BASIC hace:  CLEAR150,&HDDFF : BLOAD"TEXTOS",R : ... DEFUSR2=&HDE00
;  INSTALA copia los textos y los glifos a la VRAM libre de SCREEN 2
;  (1BA0h-1FFFh y 3B80h-3FFFh) y calcula el slot de la RAM de la página 3.
;  Luego MSXGRP se carga encima de todo lo que no es residente (DED0h-).
;
;  Q=USR2(n)       escribe el mensaje n en la posición gráfica actual
;                  (la de PRESET), con el color de COLOR, como PRINT#1.
;  Q=USR2(1000+n)  igual, pero con un BEEP en cada letra (pantalla final).
;  En el mensaje: 00h = fin, 0Ah = salto de línea (vuelve a la x inicial).
;  Códigos 80h-92h: glifos propios (á é í ó ú ñ ¿ ¡ ♥ ○ ● ...) que se ven
;  igual en un MSX japonés y en uno europeo: se copian a BUF y se apunta
;  CGPNT a BUF-código*8 mientras la BIOS dibuja ese carácter.

GRPPRT  equ 008Dh
RDVRM   equ 004Ah
LDIRVM  equ 005Ch
BEEP    equ 00C0h
FRCINT  equ 2F8Ah               ; BASIC: DAC -> entero en HL
CGPNT   equ 0F91Fh
GRPACX  equ 0FCB7h
GRPACY  equ 0FCB9h
EXPTBL  equ 0FCC1h

VTXT1   equ 1BA0h               ; 1B80h-1B9Fh: paleta de SCREEN 2 en un MSX2
VGLIF   equ 3B80h               ; tras los 28 sprites del juego (3800h-3B7Fh)

        include "textos_datos.asm"      ; NGLIF, LEN1, LEN2, DATOS1, DATOS2

VTXT2   equ VGLIF+NGLIF*8

        org 0DDFAh
        dw RESIDENTE,FINAL-1,INSTALA    ; cabecera BSAVE

RESIDENTE:
USR2:   call FRCINT             ; HL = número de mensaje
        ld de,-1000
        add hl,de
        sbc a,a                 ; A = FFh si n >= 1000 (modo lento)
        ld (LENTO),a
        jr c,BUSCA0
        ld de,1000
        add hl,de
BUSCA0: ld de,VTXT1
BUSCA:  ld a,h
        or l
        jr z,IMPRIME
SALTA:  call LEEV               ; salta n mensajes
        or a
        jr nz,SALTA
        dec hl
        jr BUSCA
IMPRIME:
        ld hl,(GRPACX)
        ld (XINI),hl
BUCLE:  call LEEV
        or a
        ret z
        cp 0Ah
        jr z,NUEVA
        push de
        cp 80h
        jr c,NORMAL
        cp 80h+NGLIF
        jr nc,NORMAL
        call ESPECIAL
        jr SIGUE
NORMAL: call GRPPRT
SIGUE:  ld a,(LENTO)
        or a
        call nz,BEEP
        pop de
        jr BUCLE
NUEVA:  ld hl,(XINI)
        ld (GRPACX),hl
        ld hl,(GRPACY)
        ld bc,8
        add hl,bc
        ld (GRPACY),hl
        jr BUCLE

; LEEV: A = VRAM(DE), DE+1; al llegar a 2000h sigue en VTXT2
LEEV:   push hl
        ex de,hl
        call RDVRM
        inc hl
        push af
        ld a,h
        cp 20h
        jr nz,LEEV2
        ld hl,VTXT2
LEEV2:  pop af
        ex de,hl
        pop hl
        ret

; ESPECIAL: dibuja el código A (80h..) con su glifo de la VRAM
ESPECIAL:
        ld c,a
        sub 80h
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,VGLIF
        add hl,de
        ld de,BUF
        ld b,8
CPG:    call RDVRM
        ld (de),a
        inc hl
        inc de
        djnz CPG
        ld a,(CGPNT)
        ld (GUARDA),a
        ld hl,(CGPNT+1)
        ld (GUARDA+1),hl
        ld a,(SLOTRAM)
        ld (CGPNT),a
        ld l,c
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ex de,hl
        ld hl,BUF
        or a
        sbc hl,de
        ld (CGPNT+1),hl         ; CGPNT = BUF - código*8
        ld a,c
        call GRPPRT
        ld a,(GUARDA)
        ld (CGPNT),a
        ld hl,(GUARDA+1)
        ld (CGPNT+1),hl
        ret

LENTO:  db 0
XINI:   dw 0
GUARDA: db 0,0,0
SLOTRAM: db 0
BUF:    db 0,0,0,0,0,0,0,0

; ---------------------------------------------------------------
; INSTALA (se ejecuta una vez por BLOAD ,R; luego la pisa MSXGRP)
INSTALA:
        in a,(0A8h)             ; slot primario de la página 3
        rlca
        rlca
        and 3
        ld c,a
        ld e,a
        ld d,0
        ld hl,EXPTBL
        add hl,de
        ld a,(hl)
        and 80h
        jr z,NOEXP
        or c
        ld c,a
        ld a,(0FFFFh)           ; subslot (complementado)
        cpl
        rlca
        rlca
        and 3
        rlca
        rlca
        or c
        ld c,a
NOEXP:  ld a,c
        ld (SLOTRAM),a
        ld hl,DATOS1
        ld de,VTXT1
        ld bc,LEN1
        call LDIRVM
        ld hl,DATOS2
        ld de,VGLIF
        ld bc,LEN2
        call LDIRVM
        ret

        include "textos_blob.asm"
FINAL:
