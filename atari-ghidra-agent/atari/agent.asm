; Atari800 H: live job client. E: console, H1: mailbox. No built-in hardware H: driver.
; On Atari800 configure H1 and -hreadwrite; companion bridge watches the same directory.
        org $2000
start   lda #<banner
        sta ptr
        lda #>banner
        sta ptr+1
        lda #banner_end-banner
        jsr prints
        ; Read a bounded host-relative sample name from the E: editor.
        ldx #0
        lda #5
        sta $0342,x
        lda #<input
        sta $0344,x
        lda #>input
        sta $0345,x
        lda #80
        sta $0348,x
        lda #0
        sta $0349,x
        jsr $e456
        tya
        bpl inputok
        jmp failure
inputok ; Require a nonempty line ending in ATASCII EOL; no overrun.
        ldy #0
findend lda input,y
        cmp #$9b
        beq found
        iny
        cpy #80
        bne findend
        jmp failure
found   cpy #0
        bne valid
        jmp failure
valid   iny
        sty inputlen
        ; Remove old ready marker before writing, so a previous run cannot be consumed.
        ldx #$10
        lda #33              ; DELETE, absent is harmless
        sta $0342,x
        lda #<ready
        sta $0344,x
        lda #>ready
        sta $0345,x
        jsr $e456
        tya
        bpl resetok
        cpy #170             ; file not found
        beq resetok
        jmp failure
resetok ; Write request. Closing makes it visible to the bridge; EOL is commit marker.
        ldx #$10
        lda #3
        sta $0342,x
        lda #8
        sta $034a,x
        lda #<req
        sta $0344,x
        lda #>req
        sta $0345,x
        jsr $e456
        tya
        bpl requestopen
        jmp failure
requestopen
        ldx #$10
        lda #11
        sta $0342,x
        lda #<input
        sta $0344,x
        lda #>input
        sta $0345,x
        lda inputlen
        sta $0348,x
        lda #0
        sta $0349,x
        jsr $e456
        tya
        bpl requestwritten
        jmp failureclose
requestwritten
        ldx #$10
        lda #12
        sta $0342,x
        jsr $e456
        tya
        bpl requestclosed
        jmp failure
requestclosed
        lda #<waiting
        sta ptr
        lda #>waiting
        sta ptr+1
        lda #waiting_end-waiting
        jsr prints
        ; Wait for fresh H1:AGENT.RDY; bridge removes stale artifacts before accepting request.
        ; It writes RPT completely then closes and publishes RDY atomically.
        ; If the bridge stops, press Atari BREAK to leave; no timeout clock is claimed.
wait    ldx #$10
        lda #3
        sta $0342,x
        lda #4
        sta $034a,x
        lda #<ready
        sta $0344,x
        lda #>ready
        sta $0345,x
        jsr $e456
        tya
        bpl gotready
        ; Altirra OS retains the IOCB after a failed OPEN. Close before retrying.
        ldx #$10
        lda #12
        sta $0342,x
        jsr $e456
        ; delay loop; user can BREAK out via the OS
        ldy #$ff
outer   ldx #$ff
inner   dex
        bne inner
        dey
        bne outer
        jmp wait
gotready
        ldx #$10
        lda #12
        sta $0342,x
        jsr $e456
        ; Stream fresh report to E:, one byte at a time.
        ldx #$10
        lda #3
        sta $0342,x
        lda #4
        sta $034a,x
        lda #<report
        sta $0344,x
        lda #>report
        sta $0345,x
        jsr $e456
        tya
        bmi failure
read    ldx #$10
        lda #7
        sta $0342,x
        lda #<buffer
        sta $0344,x
        lda #>buffer
        sta $0345,x
        lda #1
        sta $0348,x
        lda #0
        sta $0349,x
        jsr $e456
        cpy #$88
        beq done
        tya
        bmi failureclose
        ldx #0
        lda #11
        sta $0342,x
        lda #<buffer
        sta $0344,x
        lda #>buffer
        sta $0345,x
        lda #1
        sta $0348,x
        lda #0
        sta $0349,x
        jsr $e456
        tya
        bpl read
failureclose
        ldx #$10
        lda #12
        sta $0342,x
        jsr $e456
failure lda #<error
        sta ptr
        lda #>error
        sta ptr+1
        lda #error_end-error
        jsr prints
        rts
done    ldx #$10
        lda #12
        sta $0342,x
        jsr $e456
        rts
; X is reset by CIO, ptr resides in program RAM, no zero-page reservation.
prints  pha
        ldx #0
        lda #11
        sta $0342,x
        lda ptr
        sta $0344,x
        lda ptr+1
        sta $0345,x
        pla
        sta $0348,x
        lda #0
        sta $0349,x
        jsr $e456
        rts
ptr .word 0
inputlen .byte 0
input .ds 80
buffer .byte 0
req .byte 'H1:AGENT.REQ',$9b
ready .byte 'H1:AGENT.RDY',$9b
report .byte 'H1:AGENT.RPT',$9b
banner .byte 'GHIDRA LIVE - SAMPLE NAME: ' 
banner_end
waiting .byte $9b,'SUBMITTED. WAITING FOR ANALYSIS...',$9b
waiting_end
error .byte $9b,'CIO ERROR OR INVALID INPUT',$9b
error_end
        run start
