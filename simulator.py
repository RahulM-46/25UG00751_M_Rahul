MAX_STACK = 10
MAX_LOCALS = 10

stack = []
locals = [0] * MAX_LOCALS


def push(value):
    if len(stack) >= MAX_STACK:
        print("Stack Overflow")
        return

    stack.append(value)


def pop():
    if len(stack) == 0:
        print("Stack Underflow")
        return 0

    return stack.pop()


def execute(program):

    pc = 0

    while pc < len(program):

        parts = program[pc].split()
        opcode = parts[0]

        if opcode == "ldc":

            value = int(parts[1])
            push(value)
            pc += 1

        elif opcode == "read":

            value = int(input("Enter integer: "))
            push(value)
            pc += 1

        elif opcode == "print":

            print("Output:", stack[-1])
            pc += 1

        elif opcode == "iload":

            index = int(parts[1])
            push(locals[index])
            pc += 1

        elif opcode == "istore":

            index = int(parts[1])
            locals[index] = pop()
            pc += 1

        elif opcode == "iadd":

            b = pop()
            a = pop()
            push(a + b)
            pc += 1

        elif opcode == "isub":

            b = pop()
            a = pop()
            push(a - b)
            pc += 1

        elif opcode == "imul":

            b = pop()
            a = pop()
            push(a * b)
            pc += 1

        elif opcode == "idiv":

            b = pop()
            a = pop()

            if b == 0:
                print("Cannot divide by zero")
                return

            push(a // b)
            pc += 1

        elif opcode == "ifeq":

            value = pop()
            target = int(parts[1])

            if value == 0:
                pc = target
            else:
                pc += 1

        elif opcode == "iflt":

            value = pop()
            target = int(parts[1])

            if value < 0:
                pc = target
            else:
                pc += 1

        elif opcode == "ifgt":

            value = pop()
            target = int(parts[1])

            if value > 0:
                pc = target
            else:
                pc += 1

        else:

            print("Unknown instruction:", opcode)
            return


def read_program(filename):

    program = []

    try:

        with open(filename, "r") as file:

            for line in file:

                line = line.strip()

                if line:
                    program.append(line)

    except FileNotFoundError:

        print("ERROR: File not found:", filename)
        return []

    return program


filename = input("Enter bytecode file name: ")

program = read_program(filename)

print("\nProgram loaded:")
print(program)

if len(program) == 0:

    print("ERROR: No instructions found in the file.")

else:

    print("\n--- Starting Simulation ---")

    execute(program)

    print("--- Simulation Finished ---")