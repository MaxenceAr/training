<<<<<<< HEAD
from models.centrale import Centrale
from models.parc import Parc
from utils.affichage import afficher_parc

p1=Parc(name="p1",centrales=[])
c1=Centrale(name='c1',capacite_mw=1000,type_centrale="nuclear",production_mwh=0)
c2=Centrale(name='c2',capacite_mw=1500,type_centrale="nuclear",production_mwh=0)
p1.ajouter_centrale(c1)
p1.ajouter_centrale(c2)
c1.produire(1)
c2.produire(1)

=======
from models.centrale import Centrale
from models.parc import Parc
from utils.affichage import afficher_parc

p1=Parc(name="p1",centrales=[])
c1=Centrale(name='c1',capacite_mw=1000,type_centrale="nuclear",production_mwh=0)
c2=Centrale(name='c2',capacite_mw=1500,type_centrale="nuclear",production_mwh=0)
p1.ajouter_centrale(c1)
p1.ajouter_centrale(c2)
c1.produire(1)
c2.produire(1)

>>>>>>> 7480c6f (Structure de base)
afficher_parc(p1)