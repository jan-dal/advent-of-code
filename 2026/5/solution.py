

raw_input = ""

with open("input", "r") as f:
    raw_input = f.read().strip()

test = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def parse(s):
    commands = {
            "num": [],
            "mul": [],
            "div": [],
            "repl": dict(),
            "octal": False,
            "back": False,
    }

    instr = s.split(" ")
    
    for cmd in instr:
        if "*" in cmd:
            commands['mul'].append(int(cmd[2]))
        elif "/" in cmd:
            commands['div'].append(int(cmd[2]))
        elif ">" in cmd:
            commands['repl'][int(cmd[1])] = int(cmd[4])
        elif cmd == "[oct]":
            commands['octal'] = True
        elif cmd == "[bksp]":
            commands['back'] = True
        else:
            commands['num'].append(int(cmd[1]))

    return commands


def make_numbers(commands, max_op = 3):
    numbers = set([0])

    def step():
        for n in list(numbers):
            # Concatenate
            if n < 1000:
                for x in commands["num"]:
                    numbers.add(int(str(n) + str(x)))
            
            # Multiply
            for x in commands["mul"]:
                res = n * x
                if res < 10000: numbers.add(res)

            # Divide
            for x in commands["div"]:
                numbers.add(n // x)

            # Replace
            for s, t in commands["repl"].items():
                res = int(str(n).replace(str(s), str(t)))
                if res < 10000: numbers.add(res)

            # Octal
            res = int(oct(n)[2:])
            if res < 10000: numbers.add(res)

            # Backspace
            if n >= 10: numbers.add(int(str(n)[:-1]))
    
    for i in range(max_op):
        old_size = len(numbers)
        step()
        new_size = len(numbers)

        if old_size == new_size: break

    return numbers


print(sum(make_numbers(parse(test), max_op=1000)))

print(sum(make_numbers(parse(raw_input), max_op=1000)))
