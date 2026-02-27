#➢ Klase hori eu_en hiztegi elebidunak errepresentatzeko erabiltzen da:
#▪ Hiztegia errepresentatzeko dictionary objektu bat erabiltzen da, non gakoak
#jatorrizko hitzak diren eta elementuak, berriz, gakoen itzulpenak.
#▪ __init__ eta __str__ metodoez gain, beste hauek ere izango ditu:
#▪ def kargatu(self, fitxategia, jatorria):
#- fitxategia: string motako parametro bat da, eta testu-fitxategi baten izena
#adierazten du.
#➢ Testu-fitxategiak honako egitura du: lerro bakoitzean bi hitz, zuriuneez
#bereizita, non lehenengoa euskarazkoa den eta bigarrena bere
#ingelesezko ordaina
#- jatorria: “eu” edo “en”
#▪ def kontsultatu (self,hitza):
#- hitza argumentuaren ordaina itzultzen du hiztegi horretan
#- string hutsa itzuliko du hitza hiztegian ez badago

class Hiztegia:

    def kontsultatu(self, hitza):
        return self.dictionary.get(hitza, "")
    def __init__(self):
        self.dictionary = {}
    def __str__(self):
        if not self.dictionary:
            return "Hiztegia hutsik dago."
        emaitza = "Hiztegiaren edukia:\n"
        for gakoa, balioa in self.dictionary.items():
            emaitza += f"  {gakoa} -> {balioa}\n"
        return emaitza

    def kargatu(self, fitxategia, jatorria):
        try:
            with open(fitxategia, "r", encoding="utf-8") as f:
                for i in f:
                    emaitza = i.split()
                    if len(emaitza) == 2:
                        eu, en = emaitza[0], emaitza[1]
                        if jatorria == "eu":
                            self.dictionary[eu] = en
                        elif jatorria == "en":
                            self.dictionary[en] = eu
        except FileNotFoundError:
            print(f"Errorea: '{fitxategia}' ez da aurkitu.")
        except Exception as e:
            print(f"Beste errore bat gertatu da: {e}")


hiztegia= Hiztegia()
print("Hiztegia hau da1:",hiztegia)
hiztegia.kargatu("hitzak.txt","eu")
print("KAIXO-ren hituzlpena:" ,hiztegia.kontsultatu("kaixo"))
print("JIJIJIJA-ren hituzlpena:" ,hiztegia.kontsultatu("jijijija"))
print("Hiztegia hau da2:",hiztegia)




