def rival_factions(rivalries):
    # map each player to their team
    team_map = {}
    # rover's job
    def rover(node):
        team_map[node] = 0
        def helper(player):
            for rival in rivalries[player]:
                if rival in team_map:
                    if team_map[rival] == team_map[player]:
                        return False
                else:
                    team_map[rival] = 1 - team_map[player]
                    if not helper(rival):
                        return False
            return True
        return helper(node)
    # helicopter going through each member
    for member in range(len(rivalries)):
        if member not in team_map:
            if not rover(member):
                return False
    return True

assert rival_factions([[1, 3], [0, 2], [1, 3], [0, 2]]) is True
assert rival_factions([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) is False
assert rival_factions([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]]) is False
assert rival_factions([[], [2], [1], []]) is True
assert rival_factions([[1], [0], [3, 4], [2, 4], [2, 3]]) is False
assert rival_factions([[]]) is True
assert rival_factions([[1], [0, 2, 3], [1, 3], [1, 2]]) is False
print("All test cases passed!")
