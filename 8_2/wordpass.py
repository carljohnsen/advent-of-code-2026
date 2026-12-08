seed = input().split()[-1]
og_seed = seed[:]
start = int(input().split()[-1])
new_start = 100_000_000_000_000
length = int(input().split()[-1])

i = 0
cnt = 1
while i < 9: #start+length:
    #print (list(reversed(range(i, i+cnt))))
    new_part = seed[i:i+cnt][::-1]
    print (list(map(og_seed.index, new_part)))
    seed += new_part
    i += 1
    cnt += 1

print (seed[start-1:start-1+length])
