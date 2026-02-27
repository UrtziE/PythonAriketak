#Motxila izeneko klasea sortu eta erabili.
#➢ Klase horrek, metodo eraikitzaileaz gain, __str__ (edukiak erakusteko) eta sartu
#metodoak izango ditu.
#▪ sartu metodoak objektu bat sartzen du motxilan.
class Motxila:
    def __init__(self):
        self.itemSartu=[]
    def __str__(self):
        itemlist="Hemen daude item-ak: "
        for i in range(len(self.itemSartu)):
            if i<len(self.itemSartu)-1:
             itemlist+=self.itemSartu[i]+","
            else:
                itemlist+=self.itemSartu[i]
        return itemlist
    def sartu(self,item):
        self.itemSartu.append(item)
#➢ Motxila klasea honela erabili:
#m2 = Motxila()
#m3 = Motxila()
#m2.sartu('bokadilloa')
#m2.sartu('giltza sorta')
#print m2
#print m3
m2 = Motxila()
m3 = Motxila()
m2.sartu('bokadilloa')
m2.sartu('giltza sorta')
print (m2)
print (m3)