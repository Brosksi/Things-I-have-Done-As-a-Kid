import math

lim = 10000000

primes = [True] * (lim +1) # the plus 1 for 0

primes[0] = False
primes[1] = False

for j in range(2, int(math.sqrt(lim) +1)):
  if primes[j] == True:
    for k in range (j**2, (lim+1), j):
      primes[k] = False

prime = []

for l in range (2, (lim+1)):
  if primes[l] == True:
    prime.append(l)



prime_sums = set()

for n in range(len(prime)):
  for r in range (len(prime)):
    s = prime[n] + prime[r]

    if s >= lim:
      break
    
    prime_sums.add(s)


not_sum_of_2 = []
sum_of_2 = []



n = 1

while n**2 < lim:
  sq = n**2
  if sq not in prime_sums:
    not_sum_of_2.append(sq)
  else:
    sum_of_2.append(sq)

  n+= 1

all = int(len(not_sum_of_2) + len(sum_of_2))

print(f" the ration between squares that can be represented as the sum of 2 primes and total squares is {(len(sum_of_2))/(all)}")

