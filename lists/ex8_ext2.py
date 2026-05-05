alpha_nums = [('a', 2), ('c', 1), ('b', 1), ('d', 2)]

from operator import itemgetter

alpha_nums.sort(key= itemgetter(1))
alpha_nums.sort(key= itemgetter(0), reverse=True)


print(alpha_nums)