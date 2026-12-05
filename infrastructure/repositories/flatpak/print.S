/* Original x86-64 Linux output fixture. No toolchain or library in the runtime. */
.section .rodata
message: .ascii MESSAGE
end_message:
.section .text
.globl _start
_start:
    mov $1, %eax             /* write(fd=1, buffer, length) */
    mov $1, %edi
    lea message(%rip), %rsi
    mov $(end_message-message), %edx
    syscall
    mov $60, %eax            /* exit(status=0) */
    xor %edi, %edi
    syscall
.section .note.GNU-stack,"",@progbits
