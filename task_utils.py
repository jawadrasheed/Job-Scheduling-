import os, time, random
from math import prod
from typing import List, Tuple

Task = Tuple[int, int, int, int, int]  # (id, exec_time, period, deadline, arrival)
Instance = Tuple[Task, int]

def generate_directories(destdir: str, n_dirs=10000, files_per=128):
    os.makedirs(destdir, exist_ok=True)
    for i in range(n_dirs):
        di = os.path.join(destdir, str(i))
        os.makedirs(di, exist_ok=True)
        for k in range(files_per):
            with open(os.path.join(di, f"{k}.txt"), "w") as f:
                f.write(str(random.randint(0, 5)))

def read_tasks_from_dirs(destdir: str, max_dirs=100):
    tasks = []
    for idx, d in enumerate(sorted(os.listdir(destdir))):
        if idx >= max_dirs:
            break
        sub = os.path.join(destdir, d)
        if os.path.isdir(sub):
            for fname in sorted(os.listdir(sub)):
                path = os.path.join(sub, fname)
                with open(path) as f:
                    deadline = int(f.read().strip())
                task_id = int(d)
                exec_t = deadline
                periodicity = deadline * 2
                arrival = 0
                tasks.append((task_id, exec_t, periodicity, deadline, arrival))
    return tasks

def lcm(numbers: List[int]) -> int:
    def gcd(a, b):
        while b: a, b = b, a % b
        return a
    l = 1
    for n in numbers:
        l = (l * n) // gcd(l, n)
    return l

def schedule_edf(tasks: List[Task]):
    print("Scheduling with EDF")
    u = sum(t[1] / t[2] for t in tasks)
    print(f"Utilization = {u:.2f}")
    if u > 1:
        raise RuntimeError("Tasks are not feasible under EDF")

    L = lcm([t[2] for t in tasks])
    print(f"LCM(periods) = {L}")

    instances = [(t, j * t[2]) for t in tasks for j in range(1, L // t[2] + 1)]
    instances.sort(key=lambda x: x[1])

    time_left = [t[1] if t[4] == 0 else 0 for t in tasks]
    timeline = []

    for time in range(L):
        for idx, t in enumerate(tasks):
            if time == t[4] or (time > t[4] and time % t[2] == 0):
                time_left[idx] = t[1]

        chosen = None
        for i, (inst_t, _) in enumerate(instances):
            idx = inst_t[0] - 1
            if time_left[idx] > 0:
                chosen = i
                break
        if chosen is not None:
            timeline.append(instances[chosen][0][0])
            idx = instances[chosen][0][0] - 1
            time_left[idx] -= 1
            if time_left[idx] == 0:
                instances.pop(chosen)
        else:
            timeline.append(0)

    result = []
    prev = timeline[0]
    start = 0
    for i, val in enumerate(timeline[1:], 1):
        if val != prev:
            result.append((start, i, prev))
            start = i
            prev = val
    result.append((start, L, prev))
    return result
