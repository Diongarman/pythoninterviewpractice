
import itertools

def pair_mod_cycle(mod_cycle_size, count_to):

    a = [i for i in range(count_to + 1)]
    b = [j for j in range(mod_cycle_size)]

    res = list(zip(a, itertools.cycle(b)))

    return res

res = pair_mod_cycle(2, 7)
print(res)