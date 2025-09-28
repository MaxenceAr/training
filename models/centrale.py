class Centrale : 
    def __init__(self,name,capacite_mw,type_centrale,production_mwh=0):
        self.name=name
        self.capacite_mw=capacite_mw
        self.type_centrale=type_centrale
        self.production_mwh=production_mwh
    def produire(self,heures) :
        self.production_mwh=self.capacite_mw*heures
    def __str__(self):
        return(f'Production : {self.production_mwh}')