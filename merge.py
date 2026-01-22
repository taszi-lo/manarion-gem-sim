import random

def merge_once(gem, upgrade_chance):
    """Upgrading each tier with upgrade_chance."""
    if random.randint(1,100000) <= upgrade_chance*1000:
        if gem.resonance < 6:
            gem.resonance += 1
    if random.randint(1,100000) <= upgrade_chance*1000:
        if gem.luster < 6:
            gem.luster += 1
    if random.randint(1,100000) <= upgrade_chance*1000:
        if gem.clarity < 6:
            gem.clarity += 1

def find_duplicates(gems):
    """Find and return two identical gems, or None if there aren't any."""
    for i in range(len(gems)):
        for j in range(i+1, len(gems)):
            if gems[i] == gems[j]:
                return gems[i], gems[j]
    return None