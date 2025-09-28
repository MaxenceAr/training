class Parc:
    def __init__(self, name, centrales):
        self.centrales=centrales
        self.name=name
    def ajouter_centrale(self,centrale):
        self.centrales.append(centrale)
    def production_total(self) :
        p=0
        for c in self.centrales:
            p=p+c.production_mwh
        return(p)
    def __str__ (self):
        return (f"production du parc = {self.production_total()}")
