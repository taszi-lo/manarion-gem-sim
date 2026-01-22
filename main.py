from gemcut import Gem
import merge
import log

def simulator():
    upgrade_chance = 25 # Put your ugprade chance here
    attempts = 1000 # Put the amount of gems you want to cut and merge here (keep it moderate, python is a snake not a race horse)

    gems = [Gem(upgrade_chance) for _ in range(attempts)]
    print("After cutting:")
    log.print_tiers(gems)
    while True:
        pair = merge.find_duplicates(gems)
        if pair is None:
            break
        gem1, gem2 = pair
        gems.remove(gem1)
        gems.remove(gem2)
        merged_gem = Gem.__new__(Gem)
        merged_gem.resonance = gem1.resonance
        merged_gem.luster = gem1.luster
        merged_gem.clarity = gem1.clarity
        merge.merge_once(merged_gem, upgrade_chance)
        gems.append(merged_gem)
    print("\nAfter merging identicals:")
    log.print_tiers(gems)
    log.print_top_gems(gems, 5)

if __name__ == "__main__":
    simulator()