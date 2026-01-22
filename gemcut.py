import random
class Gem:
    """Class for the manarion gems."""
    def __init__(self, upgrade_chance):
        """Initializing base values."""
        self.resonance = 0
        self.luster = 0
        self.clarity = 0
        self.cut(upgrade_chance)

#cutting
    def cut(self, upgrade_chance):
        """Method for cutting a single gem."""
        while random.randint(1,100000) <= upgrade_chance * 1000:
            quality = random.choice(['resonance','luster','clarity'])
            if quality == 'resonance' and self.resonance < 6:
                self.resonance += 1
            elif quality == 'luster' and self.luster < 6:
                self.luster += 1
            elif quality == 'clarity' and self.clarity < 6:
                self.clarity += 1
    
    def __eq__(self, other):
        """Two gems are equal if all their qualities match."""
        return (self.resonance == other.resonance and
                self.luster == other.luster and
                self.clarity == other.clarity)
