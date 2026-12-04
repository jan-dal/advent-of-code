UNKNOWN = "?"

test = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

raw_input = ""

with open("input", "r") as f:
    raw_input = f.read()

def parse(txt):
    return txt.strip().split("\n")
    
def find_shortest(bar):
    uchr = list(set(bar) - set(UNKNOWN))
    if len(uchr) == 0: return 1

    def fill_prefix(seq_len):
        seq = ""
        for i in range(seq_len):
            c = bar[i]
            schars = set(bar[i::seq_len] + c) - set(UNKNOWN)
            if len(schars) == 0:
                seq += uchr[0]
            elif len(schars) == 1:
                seq += schars.pop()
            else:
                return False
        
        return seq

    seq_len = 1
    seq = fill_prefix(seq_len)

    while not seq and seq_len <= len(bar):
        seq = fill_prefix(seq_len)
        seq_len += 1

    return len(seq)


def run(ex):
    cnt = 0
    for e in ex:
        s = find_shortest(e)
        cnt += s
    return cnt

print(run(parse(test)))
print(run(parse(raw_input)))
print(run(parse(raw_input.replace('\n', ''))))
