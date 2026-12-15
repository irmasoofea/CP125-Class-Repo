# Lab 04 Exercise 3: Tanks to Refill
def get_tanks_to_refill(levels, capacity):
    refill = []
    for i in range(len(levels)):
        if levels[i] < capacity / 4:
            refill.append(i)
        return refill