lst=[str(s) for s in input().split()]
last_name_freq={}
for name in lst:
    splitter=name.rfind(' ')
    last_name=name[splitter+1:]
    last_name_freq[last_name]=last_name_freq.get(last_name,0)+1
max_freq=max(last_name_freq.values())
for last_name,freq in sorted(last_name_freq).items():
    if freq==max_freq:
        print(last_name)
        break