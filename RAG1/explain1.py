'''
In Python’s sort() and sorted(), the key argument tells Python HOW to compare the items.

key= must be a function.

This function receives each element in the list and returns a value to sort by.

🧠 Breaking down lambda x: x[1]
✔ lambda x: x[1] creates a small anonymous function:

lambda → keyword to create a tiny 1-line function

x → the item being passed in

x[1] → return the item at index 1 (second element)

So this:

key=lambda x: x[1]


is the same as writing this full function:

def sort_key(x):
    return x[1]
'''
similarities = [
    ("chunk A", 0.459),
    ("chunk B", 0.894),
    ("chunk C", 0.125),
    ("chunk D", 0.663)
]

similarities.sort(key=lambda x: x[1], reverse=True)

print(similarities)

for chunk, similarity in similarities:
    print(f" - (similarity: {similarity: .2f}) {chunk} ")

from decimal import Decimal

for chunk, similarity in similarities:
    sim = Decimal(str(similarity))
    print(sim)
    print(f"{sim:.2f}")

from decimal import Decimal, ROUND_HALF_UP

for chunk, similarity in similarities:
    sim = Decimal(str(similarity))
    sim_rounded = sim.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    print(sim, sim_rounded)

print([f' - {chunk}' for chunk, similarity in similarities])
print("\n".join(f' - {chunk}' for chunk, similarity in similarities))
print("--------------".join(f' - {chunk}' for chunk, similarity in similarities))
print("--------------".join([f' - {chunk}' for chunk, similarity in similarities]))


'''
end=""	Print without a newline (continue on same line)
flush=True	Immediately force the output to appear (don’t wait for buffer)
'''
print("A", end="")
print("B")

import time
for i in range(5):
    print(i, end="")
    time.sleep(1)
print("----------------- stream ---------------")
for i in range(5):
    print(i, end="", flush=True)
    time.sleep(1)