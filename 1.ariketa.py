#v datetime paketea erabiliz:

#➢ Data bat eskatu (uuuu/hh/ee formatuan), eta zein astegun den adierazten du.
#➢ Aurrekoa bezala, baina asteguna euskaraz ematen du.
#➢ Jaiotze-data bat eskatu, eta idazten du: zenbat urte dituen egun horretan jaiotakoak
#eta zenbat egun, ordu, minutu eta segundo falta zaizkion hurrengo urtebetetzerako.'
import datetime

#1➢ gaur zein astegun den idazten du.
print("Gaurko asteguna:", datetime.date.today().strftime('%A'))
#2➢ Data bat eskatu (uuuu/hh/ee formatuan), eta zein astegun den adierazten du.
gaur1=datetime.date.today()
print("Gaur:", gaur1, gaur1.strftime('%A'))
#3➢ Aurrekoa bezala, baina asteguna euskaraz ematen du.
astegunak_eus = {
    "Monday": "Astelehena",
    "Tuesday": "Asteartea",
    "Wednesday": "Asteazkena",
    "Thursday": "Osteguna",
    "Friday": "Ostirala",
    "Saturday": "Larunbata",
    "Sunday": "Igandea"
}
gaur_en=datetime.date.today()
print("Gaurko asteguna euskeraz:",gaur_en, astegunak_eus[gaur_en.strftime('%A')])
#4➢ Jaiotze-data bat eskatu, eta idazten du: zenbat urte dituen egun horretan jaiotakoak
#eta zenbat egun, ordu, minutu eta segundo falta zaizkion hurrengo urtebetetzerako.
jaiotze_str = input("Sartu zure jaiotze-data (uuuu/hh/ee): ")
jaiotze_data = datetime.datetime.strptime(jaiotze_str, "%Y/%m/%d")
gaur=datetime.datetime.now()
adina = gaur.year - jaiotze_data.year - ((gaur.month, gaur.day) < (jaiotze_data.month, jaiotze_data.day))
print(f"Gaur egun {adina} urte dituzu.")

aurtengo_ubetetze = jaiotze_data.replace(year=gaur.year)

if aurtengo_ubetetze < gaur:
    hurrengo_ubetetze = aurtengo_ubetetze.replace(year=gaur.year + 1)
else:
    hurrengo_ubetetze = aurtengo_ubetetze

falta_dena = hurrengo_ubetetze - gaur
egunak = falta_dena.days
segundu_totalak = falta_dena.seconds
orduak = segundu_totalak // 3600
minutuak = (segundu_totalak % 3600) // 60
segundoak = segundu_totalak % 60
print(f"Falta dena: {egunak} egun. {orduak}ordu, {minutuak}minutu {segundoak}segundu falta zaizkizu urteak betetzeko")

