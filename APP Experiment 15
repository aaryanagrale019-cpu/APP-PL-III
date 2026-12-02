import gc
import time
import tracemalloc

class Demo:
    def __init__(self):
        self.ref = self

tracemalloc.start()

print("Garbage Collection Enabled:", gc.isenabled())

objects = []

for i in range(100000):
    objects.append(Demo())

objects = None

print("Garbage Objects Before Collection:", gc.collect())

current, peak = tracemalloc.get_traced_memory()

print("Memory Usage After Collection:")
print("Current Memory:", current / 1024, "KB")
print("Peak Memory:", peak / 1024, "KB")

start = time.time()

for i in range(5):
    gc.collect()

end = time.time()

print("Time Taken for Manual Garbage Collection:", end - start, "seconds")

print("Garbage Collection Statistics:")
print(gc.get_stats())

tracemalloc.stop()
