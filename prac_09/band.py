"""Band Class"""

class Band:
    """Class representation of a band."""

    def __init__(self, band_name):
        """Initialise a band object."""
        self.band_name = band_name
        self.musicians = []

    def play(self):
        """Play instrument by a musician."""
        for musician in self.musicians:
            print(musician.play())

    def add(self, musician):
        """Add musician to musicians list."""
        self.musicians.append(musician)

    def __str__(self):
        """Return a string representation of band attributes."""
        return f"{self.band_name} ({", ".join([str(musician) for musician in self.musicians])})"
