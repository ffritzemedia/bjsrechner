# Create tables for Bundesjugendspiele https://www.bundesjugendspiele.de/handbuch/wettkampf-leichtathletik/auswertung-formeln-und-beispiele-zur-punkteberechnung/

import math

# Sprint/Lauf tables for different distances {time in sec : points}
# female
sprintW50 = {round(13.4 - k/10,1): int((50/(13.4 - k/10 +0.24)-3.648)/0.0066) for k in range(0, 72)}
sprintW75 = {round(18.4 - k/10,1): int((75/(18.4 - k/10 +0.24)-3.998)/0.0066) for k in range(0, 97)}
sprintW100 = {round(24.6 - k/10,1): int((100/(24.6 - k/10 +0.24)-4.0062)/0.00656) for k in range(0, 139)}
# Partitionierung der Lauftabellen für 800m weiblich
laufW800_5 = {round(390 - 5*k,0): int(((800/round(390-5*k,0))-2.0232)/0.00647) for k in range(0, 7)}
laufW800_4 = {round(356 - 4*k,0): int(((800/round(356-4*k,0))-2.0232)/0.00647) for k in range(0, 15)}
laufW800_3 = {round(297 - 3*k,0): int(((800/round(297-3*k,0))-2.0232)/0.00647) for k in range(0, 20)}
laufW800_2 = {round(238 - 2*k,0): int(((800/round(238-2*k,0))-2.0232)/0.00647) for k in range(0, 30)}
laufW800_1 = {round(179 - k,0): int(((800/round(179-k,0))-2.0232)/0.00647) for k in range(0, 60)}
# Zusammengefügte Lauftabelle für 800m
laufW800 = laufW800_5 | laufW800_4 | laufW800_3 | laufW800_2 | laufW800_1

# male
sprintM50 = {round(12.9 - k/10,1): int((50/(12.9 - k/10 +0.24)-3.79)/0.0069) for k in range(0, 72)}
sprintM75 = {round(17.9 - k/10,1): int((75/(17.9 - k/10 +0.24)-4.1)/0.00664) for k in range(0, 97)}
sprintM100 = {round(22.6 - k/10,1): int((100/(22.6 - k/10 +0.24)-4.341)/0.00676) for k in range(0, 122)}
# Partitionierung der Lauftabellen für 800m männlich
laufM1000_10 = {round(460 - 10*k,0): int(((1000/round(460-10*k,0))-2.158)/0.006) for k in range(0, 5)}
laufM1000_5 = {round(415 - 5*k,0): int(((1000/round(415-5*k,0))-2.158)/0.006) for k in range(0, 12)}
laufM1000_4 = {round(356 - 4*k,0): int(((1000/round(356-4*k,0))-2.158)/0.006) for k in range(0, 12)}
laufM1000_3 = {round(309 - 3*k,0): int(((1000/round(309-3*k,0))-2.158)/0.006) for k in range(0, 10)}
laufM1000_2 = {round(280 - 2*k,0): int(((1000/round(280-2*k,0))-2.158)/0.006) for k in range(0, 33)}
laufM1000_1 = {round(215 - k,0): int(((1000/round(215-k,0))-2.158)/0.006) for k in range(0, 75)}
#Zusammengefügte Lauftabelle für 1000m
laufM1000 = laufM1000_10 | laufM1000_5 | laufM1000_4 | laufM1000_3 | laufM1000_2 | laufM1000_1

# Weitsprung tables for different distances {distance in m : points}
weitsprungW = {round(1.21 + 4*k/100,2): int((math.sqrt(round(1.21 + 4*k/100,2))-1.0935)/0.00208) for k in range(0, 141)}
weitsprungM = {round(1.33 + 4*k/100,2): int((math.sqrt(round(1.33 + 4*k/100,2))-1.15028)/0.00219) for k in range(0, 169)}

# Wurf tables for different weights {distance in m : points}
wurfW80 = {round(4.5 + 0.5*k,1): int((math.sqrt(round(4.5 + 0.5*k,1))-2.0232)/0.00874) for k in range(0, 144)}
wurfW200 = {round(2.5 + 0.5*k,1): int((math.sqrt(round(2.5 + 0.5*k,1))-1.4149)/0.01039) for k in range(0, 144)}
wurfM80 = {round(8.0 + 0.5*k,1): int((math.sqrt(round(8.0 + 0.5*k,1))-2.8)/0.011) for k in range(0, 144)}
wurfM200 = {round(4.0 + 0.5*k,1): int((math.sqrt(round(4.0 + 0.5*k,1))-1.936)/0.0124) for k in range(0, 169)}

# low level evaluation getter

def getSprintW50(time, index = len(sprintW50)-1):
    keys = list(sprintW50.keys())
    if index < 0:
        return 0
    else:
        if keys[index] >= time:
            return sprintW50[keys[index]]
        else:
            return getSprintW50(time, index-1)

def getSprintW75(time):
    for key in reversed(sprintW75.keys()):
        if key >= time:
            return sprintW75[key]
    return 0

def getSprintW100(time):
    keys = list(sprintW100.keys())
    while len(keys) > 0:
        key = keys.pop()
        if key >= time:
            return sprintW100[key]
    return 0

def getLaufW800(time):
    for key in reversed(laufW800.keys()):
        if key >= time:
            return laufW800[key]
    return 0

def getSprintM50(time):
    for key in reversed(sprintM50.keys()):
        if key >= time:
            return sprintM50[key]
    return 0

def getSprintM75(time):
    for key in reversed(sprintM75.keys()):
        if key >= time:
            return sprintM75[key]
    return 0

def getSprintM100(time):
    keys = list(sprintM100.keys())
    while len(keys) > 0:
        key = keys.pop()
        if key >= time:
            return sprintM100[key]
    return 0

def getLaufM1000(time):
    for key in reversed(laufM1000.keys()):
        if key >= time:
            return laufM1000[key]
    return 0

def getWeitsprungW(distance):
    for key in reversed(weitsprungW.keys()):
        if key <= distance:
            return weitsprungW[key]
    return 0

def getWeitsprungM(distance):
    for key in reversed(weitsprungM.keys()):
        if key <= distance:
            return weitsprungM[key]
    return 0

def getWurfW80(distance):
    for key in reversed(wurfW80.keys()):
        if key <= distance:
            return wurfW80[key]
    return 0

def getWurfW200(distance):
    for key in reversed(wurfW200.keys()):
        if key <= distance:
            return wurfW200[key]
    return 0

def getWurfM80(distance):
    for key in reversed(wurfM80.keys()):
        if key <= distance:
            return wurfM80[key]
    return 0

def getWurfM200(distance):
    for key in reversed(wurfM200.keys()):
        if key <= distance:
            return wurfM200[key]
    return 0

# high level evaluation functions

def evalSprint(sex:str, distance:int, time:float):
    if time == 0.0:
        return 0
    if sex == 'w':
        if distance == 50:
            return getSprintW50(time)
        elif distance == 75:
            return getSprintW75(time)
        elif distance == 100:
            return getSprintW100(time)
        else:
            raise ValueError("<unknown distance>")
    elif sex == 'm':
        if distance == 50:
            return getSprintM50(time)
        elif distance == 75:
            return getSprintM75(time)
        elif distance == 100:
            return getSprintM100(time)
        else:
            raise ValueError("<unknown distance>")
    else:
        raise ValueError("<unknown gender>")

def evalLauf(sex:str, time:float):
    if time == 0.0:
        return 0
    if sex == 'w':
        return getLaufW800(time)
    elif sex == 'm':
        return getLaufM1000(time)
    else:
        raise ValueError("<unknown gender>")


def evalWeitsprung(sex:str, distance:float):
    if sex == 'w':
        return getWeitsprungW(distance)
    elif sex == 'm':
        return getWeitsprungM(distance)
    else:
        raise ValueError("<unknown gender>")

def evalWurf(sex:str, weight:int, distance:float):
    if sex == 'w':
        if weight == 80:
            return getWurfW80(distance)
        elif weight == 200:
            return getWurfW200(distance)
        else:
            raise ValueError("<unknown weight>")
    elif sex == 'm':
        if weight == 80:
            return getWurfM80(distance)
        elif weight == 200:
            return getWurfM200(distance)
        else:
            raise ValueError("<unknown weight>")
    else:
        raise ValueError("<unknown gender>")
    
def getUrkunde(age:int, gender:str, punkte:int):
    wS8 = {i+8 : 475+i*75 for i in range(0, 6)} #Liste weiblich Silber 8-13
    wS13 = {13 : 825}
    wS14 = {14+i : 850+i*25 for i in range(0, 5)} #Liste weiblich Silber 14-20
    wS = wS8 | wS13 | wS14
    wG8 = {8:625, 9:725, 10:825, 11:900, 12:975}
    wG13 = {13+i:1025+i*25 for i in range(0, 7)} #Liste weiblich Gold 13-29
    wG = wG8 | wG13
    mS = {i+8 : 450+i*75 for i in range(0, 12)} #Liste männlich Silber 8-19
    mG = {8:575, 9:675, 10:775, 11:875, 12:975, 13:1050, 14:1125, 15:1225, 16:1325, 17:1400, 18:1475, 19:1550}
    if gender == 'w':
        if age >=19:
            if punkte >= wG[19]:
                return "Ehrenurkunde"
            if punkte >= wS[19]:
                return "Silberurkunde"
        elif age >= 8:
            if punkte >= wG[age]:
                return "Ehrenurkunde"
            if punkte >= wS[age]:
                return "Silberurkunde"
        else:
            raise ValueError("<age out of range>")
    elif gender == 'm':
        if age >= 19:
            if punkte >= mG[19]:
                return "Ehrenurkunde"
            if punkte >= mS[19]:
                return "Silberurkunde"
        elif age >= 8:
            if punkte >= mG[age]:
                return "Ehrenurkunde"
            if punkte >= mS[age]:
                return "Silberurkunde"
        else:
            raise ValueError("<age out of range>")
    return "Teilnehmerurkunde"