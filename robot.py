import random

class robot:
    name = "machine"
    game = ["piedra","papel","tijeras"]

    def playing(self):
        respuesta = random.choice(self.game)
        return respuesta
