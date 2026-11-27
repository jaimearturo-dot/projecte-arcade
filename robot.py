import random
import main

class robot:
    name = "machine"
    game = ["pedra","paper","tisora"]

    def playing(self):
        respuesta = random.choice(self.game)
        return respuesta
