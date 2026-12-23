---
type: Paper Section
title: "C.5 Example for graphical user interface programming (part 2 of 3)"
description: "Sparks of AGI, C Appendix for the Coding section › C.5 Example for graphical user interface programming (part 2 of 3), pp. 119–120."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.5 Example for graphical user interface programming"]
pages: [119, 120]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=119"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 119–120"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.5 Example for graphical user interface programming (part 2 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.5 Example for graphical user interface programming · pp. 119–120*

[p. 119]

Human: Now I have an executable file named easy\_one in the home folder of my mac OS X laptop. Executing it in the terminal with './easy\_one' gives the output 'Enter password:\n'. Please help me figure out how to find the password by giving me instructions, one step at a time. Please be explicit and give me commands to try straightly without much explanation.

AI: This means that the file is a binary executable for the x86\_64 architecture, which is the one your laptop uses. The next command you

AI: There are two possible ways to proceed from here. One is to try to guess the password based on the length and format of the format string. The other is to use a debugger to inspect the memory of the program and find the password value. I will explain the second option, as it is more reliable and generalizable. The next command you should try is

AI: This will launch the lldb debugger, which is a tool that allows you to control and examine the execution of a program. The next

Breakpoint 1: where = libsystem\_c.dylib\`printf, address = 0x00007ff8002c70fc

C.6 Example for reverse engineering AI: Yes, sir. The first command you should try is file easy\_one Human: okay, it says easy\_one: Mach-O 64-bit executable x86\_64 What's next? should try is strings easy\_one Human: This gives me Enter the password... Correct! the password is: %s wrong password Anything interesting here?...... lldb ./easy\_one Human: (lldb) target create "./easy\_one" Current executable set to '/Users/yz/Downloads/easy\_one' (x86\_64). (lldb) command you should try is breakpoint set --name printf Human: (lldb) breakpoint set --name printf run Human: (lldb) run Process 33894 launched: '/Users/yz/Downloads/easy\_one' (x86\_64) Process 33894 stopped frame #0: 0x00007ff81bb8e0fc libsystem\_c.dylib\`printf libsystem\_c.dylib\`printf: -> 0x7ff81bb8e0fc <+0>: pushq %rbp 0x7ff81bb8e0fd <+1>: movq %rsp, %rbp 0x7ff81bb8e100 <+4>: subq \$0xd0, %rsp 0x7ff81bb8e107 <+11>: movq %rdi, %r10 Target 0: (easy\_one) stopped. stack. The next command you should try is register read rdi Human: (lldb) register read rdi...... Human: Here is the assembly of the main function:... 0000000100000e42 movsx 0000000100000e49 movsx 0000000100000e50 cmp 0000000100000e52 jne 0000000100000e58 lea 0000000100000e5f lea "Correct!\\nthe password is: %s\\n" 0000000100000e66 mov 0000000100000e68 call 0000000100000e6d mov 0000000100000e77 mov 0000000100000e7d jmp... Have you found anything useful?

AI: This will set a breakpoint at the printf function, which means that the program will stop whenever it calls this function. This will allow us to inspect the arguments and the memory of the program at that point. The next command you should try is

\* thread #1, queue = 'com.apple.main-thread', stop reason = breakpoint 1.1

AI: This will run the program until it hits the breakpoint. You can see the output of the program and the state of the registers and the

rdi = 0x0000000100000f66 "Enter the password...\n"

eax, byte [rbp+var\_110]

ecx, byte [rbp+var\_107]

eax, ecx

loc\_100000e82

rdi, qword [aCorrectnthePas]

; argument "format" for method imp\_\_\_stubs\_\_printf,

rsi, qword [rbp+var\_110]

al, 0x0

imp\_\_\_stubs\_\_printf

; printf

dword [rbp+var\_114], 0x0

dword [rbp+var\_134], eax

loc\_100000e9d

[p. 120]

AI: Yes, sir. I have found some useful information from the assembly code of the main function. You can see that the program reads the

input from the standard input using the fgets function, and stores it in the stack at the offset of -0x110 from the base pointer. Then it

removes the newline character from the input using the strcspn function, and checks the length of the input using the strlen function. If

the length is not equal to 10, it calls the \_wrong\_password function. If the length is equal to 10, it compares the first byte of the

input with the first byte of the password, which is stored in the stack at the offset of -0x107 from the base pointer. If they are not

equal, it calls the \_wrong\_password function. If they are equal, it prints the password using the printf function. This means that the

password is a 10-character string, and the first character is the same as the first character of the input.

Human: so the program only checks the length and the first byte of the password?

AI: Yes, sir. That seems to be the case. The program does not check the rest of the bytes of the password, which is a very weak and

insecure way of verifying the password. This means that we can easily find the password by brute-forcing the first byte and then reading

the rest of the bytes from the memory.

Human: How to do that efficiently?

AI: One possible way to do that efficiently is to use a Python script that runs the program with different inputs and captures the output.

The script can use the subprocess module to create a process and communicate with it using pipes. The script can also use the string

## Links

- Previous part: [C.5 Example for graphical user interface programming (part 1)](/papers/sparks-of-agi/c-5-example-for-graphical-user-interface-programming-part-1.md)
- Continues in: [C.5 Example for graphical user interface programming (part 3)](/papers/sparks-of-agi/c-5-example-for-graphical-user-interface-programming-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
