seed = input().split()[-1]
start = int(input().split()[-1])
length = int(input().split()[-1])

i = 0
cnt = 1
while i < start+length:
    new_part = seed[i:i+cnt][::-1]
    seed += new_part
    i += 1
    cnt += 1

print (seed[start-1:start-1+length])
