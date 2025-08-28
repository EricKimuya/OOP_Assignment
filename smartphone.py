# smartphone.py

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self._storage = storage  # protected (encapsulation)

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def get_storage(self):
        return f"Available storage: {self._storage}GB"


# Inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self, game):
        print(f"{self.brand} {self.model} with {self.gpu} is playing {game} 🎮")
