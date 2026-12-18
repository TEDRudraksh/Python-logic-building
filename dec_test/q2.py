# Q2. Give a I/P String :- Python is very Simple
#     O/p :- nohtyP si yrev elpmiS


i = "Python is very Simple"

i = i.split()

result = []
for word in i:
     result.append(word[::-1])

final = " ".join(result)

print(final)