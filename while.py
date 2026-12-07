running = 0
samples = ["12", "skip", "-3", "0", "99"]
idx = 0

while idx < len(samples):
    item = samples[idx]
    idx += 1

    if item == "0":
        break
    if not item.lstrip("-").isdigit():
        continue

    val = int(item)
    if val > 0:
        running += val

print(running)
