
l = []
s = s = "aaabaaaa"
nums = list(s)
counts = []
current_number = None
current_count = 0
for number in nums:
    if number == current_number:
        current_count += 1
    else:
        if current_number is not None:
            counts.append((current_number, current_count))
        current_number = number
        current_count = 1
if current_number is not None:
    counts.append((current_number, current_count))
for number, count in counts:
    if count < 3:
        l.append(number*count)
    if count >= 3:
        l.append(number*(2))
print(l)
a ="".join(l)
print(a)