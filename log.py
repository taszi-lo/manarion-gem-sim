TIER_NAMES = ['F', 'E', 'D', 'C', 'B', 'A', 'S']
def print_tiers(gems):
    """Print the tiers of the gems in the gems list"""
    tier_counts = [0] * 7
    for gem in gems:
        tier_counts[gem.resonance] += 1
        tier_counts[gem.luster] += 1
        tier_counts[gem.clarity] +=1
    result = [f"{TIER_NAMES[i]}:{tier_counts[i]}" for i in range(7)]
    print(result)

def get_gem_score(gem):
    """Evaluate gems based on the sum of their tiers."""
    return gem.resonance + gem.luster + gem.clarity

def print_top_gems(gems, n=5):
    """Print the top N gems by total tier score."""
    sorted_gems = sorted(gems, key=get_gem_score, reverse=True)
    print(f"\nTop {n} gems:")
    for i, gem in enumerate(sorted_gems[:n], 1):
        r = TIER_NAMES[gem.resonance]
        l = TIER_NAMES[gem.luster]
        c = TIER_NAMES[gem.clarity]
        score = get_gem_score(gem)
        print(f"{i}. {r}/{l}/{c} total score: {score}")
    