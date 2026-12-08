from collections import deque


def alliance_map(cities):
    visited = set()
    # rover function
    def rover(city):
        visited.add(city)
        queue = deque([city])
        while queue:
            current = queue.popleft()
            for neighbour in range(len(cities[current])):
                if cities[current][neighbour] != 0 and neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
    # helicopter's job
    provinces = 0
    for city in range(len(cities)):
        if city not in visited:
            provinces += 1
            # drop the rover here
            rover(city)
    return provinces

is_connected = [
  [1, 1, 0, 0],
  [1, 1, 1, 0],
  [0, 1, 1, 0],
  [0, 0, 0, 1]
]

print(alliance_map(is_connected))
