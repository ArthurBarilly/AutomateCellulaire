

class CA:
    def __init__(self, cfg, n):
        base = []
        for i in range(len(cfg)):
            base.append(int(cfg[i]))

        # Cas cylindre
        self.config = [base[-1]] + base + [base[0]]

        #Règle n sur 8 bits
        #110 devient 01101110
        binaire = bin(n)[2:]
        while len(binaire) < 8:
            binaire = "0" + binaire

        self.regle = []
        for i in range(len(binaire)):
            self.regle.append(int(binaire[i]))

    def next(self):
        #On garde le bord gauche
        nouvelle = [self.config[0]] 

        for i in range(1, len(self.config) - 1):
            gauche = self.config[i - 1]
            centre = self.config[i]
            droite = self.config[i + 1]
            #On prend le triplet en binaire
            #(1, 1, 0) devient 1*4 + 1*2 + 0*1 = 6
            k = gauche * 4 + centre * 2 + droite * 1
            nouvelle.append(self.regle[7 - k])
            
         #On garde le bord droit
        nouvelle.append(self.config[-1])
        self.config = nouvelle