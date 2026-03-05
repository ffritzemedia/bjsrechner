import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from resources.eval import *

class DataTable():
    def __init__ (self, year=2025, gender='w' , yearOfBirth=2012,):
        self.vt : ValuesTable = None   # muss nachher initialisiert werden  
        self.year=toga.TextInput(style=Pack(padding=5), value=year, placeholder=year, on_confirm=self.setYear, on_lose_focus=self.setYear)
        self.gender=toga.TextInput(style=Pack(padding=5), value=gender, placeholder=gender, on_confirm=self.setGender, on_lose_focus=self.setGender)
        self.yearOfBirth=toga.TextInput(style=Pack(padding=5), value=yearOfBirth, placeholder=yearOfBirth, on_confirm=self.setYearOfBirth, on_lose_focus=self.setYearOfBirth)
        self.sprintdist=toga.TextInput(style=Pack(padding=5), value=0, placeholder=0, on_confirm=self.setSprintdist, on_lose_focus=self.setSprintdist)
        self.laufdist=toga.TextInput(style=Pack(padding=5), value=0, placeholder=0, readonly=True)
        self.wurfgewicht=toga.TextInput(style=Pack(padding=5), value=0, placeholder=0, on_confirm=self.setWurfgewicht, on_lose_focus=self.setWurfgewicht)
        self.table_box=toga.Box(style=Pack(direction=ROW, padding=5))
        self.table_box=self.generateTable()

    def generateTable(self):
        columns = []
        lspacer = toga.Box(style=Pack(padding=5, flex=1))
        columns.append(lspacer)
        year_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        year_label = toga.Label("Jahr", style=Pack(padding=5))
        year_Box.add(year_label)
        year_Box.add(self.year)
        columns.append(year_Box)
        gender_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        gender_Label = toga.Label("m/w", style=Pack(padding=5)) 
        gender_Box.add(gender_Label)
        gender_Box.add(self.gender)
        columns.append(gender_Box)
        yearOfBirth_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        yearOfBirth_Label = toga.Label("Geb.-Jahr", style=Pack(padding=5))
        yearOfBirth_Box.add(yearOfBirth_Label)
        yearOfBirth_Box.add(self.yearOfBirth)
        columns.append(yearOfBirth_Box)
        self.evalSprintdistanz()
        self.evalLaufdistanz()
        self.evalWurfgewicht()
        sprintdist_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        sprintdist_Label = toga.Label("Sprintdistanz", style=Pack(padding=5))
        sprintdist_Box.add(sprintdist_Label)
        sprintdist_Box.add(self.sprintdist)
        columns.append(sprintdist_Box)
        laufdist_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        laufdist_Label = toga.Label("Laufdistanz", style=Pack(padding=5))
        laufdist_Box.add(laufdist_Label)
        laufdist_Box.add(self.laufdist)
        columns.append(laufdist_Box)
        wurfgewicht_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        wurfgewicht_Label = toga.Label("Wurfgewicht", style=Pack(padding=5))
        wurfgewicht_Box.add(wurfgewicht_Label)
        wurfgewicht_Box.add(self.wurfgewicht)
        columns.append(wurfgewicht_Box)
        rspacer = toga.Box(style=Pack(padding=5, flex=1))
        columns.append(rspacer)
        for col in columns:
            self.table_box.add(col)
        return self.table_box
        
    
    def setYear(self, widget):
        try:
            widget.placeholder = int(widget.value)
            if int(widget.value) - int(self.yearOfBirth.value)<8:
                self.yearOfBirth.value = int(widget.value) - 8
                self.yearOfBirth.placeholder = int(widget.value) -8 
            if int(widget.value) - int(self.yearOfBirth.value) > 20:
                self.yearOfBirth.value = int(widget.value) - 20
                self.yearOfBirth.placeholder = int(widget.value) -20 
            self.evalSprintdistanz()
            self.evalLaufdistanz()
            self.evalWurfgewicht()
            if self.vt != None:
                self.vt.setSprintpunkte()
                self.vt.setLaufpunkte()
                self.vt.setWurfpunkte()
                self.vt.setWeitpunkte()
                self.vt.evaluate(widget)
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Jahr eingeben!")
            
    def setGender(self, widget):
        if widget.value == 'm' or widget.value == 'M' or widget.value == 'w' or widget.value == 'W':
            self.gender.value = widget.value.lower()
            widget.placeholder = widget.value.lower()
            self.evalLaufdistanz()
            self.evalWurfgewicht()
            if self.vt != None:
                self.vt.setSprintpunkte()
                self.vt.setLaufpunkte()
                self.vt.setWurfpunkte()
                self.vt.setWeitpunkte()
                self.vt.evaluate(widget)
        else:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte nur 'm' oder 'w' eingeben!")

    def setYearOfBirth(self, widget):
        try:
            year = int(widget.value)
            if int(self.year.value) - year >= 8 and int(self.year.value) - year <= 20:
                widget.placeholder = str(year)
                self.evalSprintdistanz()
                self.evalWurfgewicht()
                if self.vt != None:
                    self.vt.setSprintpunkte()
                    self.vt.setLaufpunkte()
                    self.vt.setWurfpunkte()
                    self.vt.setWeitpunkte()
                    self.vt.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", f"Bitte ein Geburtsjahr zwischen {int(self.year.value) - 20} und {int(self.year.value) - 8} eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Geburtsjahr eingeben!")

    def setSprintdist(self, widget):
        try:
            dist = int(widget.value)
            if dist == 50 or dist == 75 or dist == 100:
                widget.placeholder = str(dist)
                if self.vt != None:
                    self.vt.setSprintpunkte()
                    self.vt.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte eine gültige Sprintdistanz (50, 75 oder 100) eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Sprintdistanz eingeben!")

    # Laufdistanz is equivalent to gender, so this setter is neither needed nor used.
    def setLaufdist(self, widget):
        try:
            dist = int(widget.value)
            if dist == 800 or dist == 1000:
                widget.placeholder = str(dist)
                if self.vt != None:
                    self.vt.setLaufpunkte()
                    self.vt.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte eine gültige Laufdistanz (800 oder 1000) eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Laufdistanz eingeben!")
            
    def setWurfgewicht(self, widget):
        try:
            gewicht = int(widget.value)
            if gewicht == 200 or gewicht == 80:
                widget.placeholder = str(gewicht)
                if self.vt != None:
                    self.vt.setWurfpunkte() 
                    self.vt.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte ein gültiges Wurfgewicht (80 oder 200) eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Wurfgewicht eingeben!")

    def evalSprintdistanz(self):
        age = int(self.year.value) - int(self.yearOfBirth.value)
        if age <14:
            self.sprintdist.value=50
            self.sprintdist.placeholder=str(50)
        elif age <16:
            self.sprintdist.value=75
            self.sprintdist.placeholder=str(75)
        else:
            self.sprintdist.value=100
            self.sprintdist.placeholder=str(100)

    def evalLaufdistanz(self):
        self.laufdist.readonly=False
        if self.gender.value=='w':
            self.laufdist.value=str(800)
            self.laufdist.placeholder=str(800)
        else:
            self.laufdist.value=1000
            self.laufdist.placeholder=str(1000)
        self.laufdist.readonly=True

    def evalWurfgewicht(self):
        age = int(self.year.value) - int(self.yearOfBirth.value)
        if self.gender.value=='w':
            if age <14:
                self.wurfgewicht.value=str(80)
                self.wurfgewicht.placeholder=str(80)
            else:
                self.wurfgewicht.value=str(200)
                self.wurfgewicht.placeholder=str(200)
        else:
            if age<12:
                self.wurfgewicht.value=str(80)  
                self.wurfgewicht.placeholder=str(80)
            else:
                self.wurfgewicht.value=str(200)
                self.wurfgewicht.placeholder=str(200)

class ValuesTable():
    def __init__ (self, datatable:DataTable):
        self.button_box : ButtonBox         # muss nachher initialisiert werden
        self.dt=datatable
        self.sprintzeit=toga.TextInput(style=Pack(padding=5), value=0.0, placeholder=0.0, on_confirm=self.setSprintzeit, on_lose_focus=self.setSprintzeit)
        self.laufzeit=toga.TextInput(style=Pack(padding=5), value="0:0", placeholder="0:0", on_confirm=self.setLaufzeit, on_lose_focus=self.setLaufzeit)  
        self.weitsprung=toga.TextInput(style=Pack(padding=5), value=0.0, placeholder=0.0, on_confirm=self.setWeitsprung, on_lose_focus=self.setWeitsprung)
        self.wurfweite=toga.TextInput(style=Pack(padding=5), value=0.0, placeholder=0.0, on_confirm=self.setWurfweite, on_lose_focus=self.setWurfweite)
        self.sprintpunkte=toga.TextInput(style=Pack(padding=5), value=0, readonly=True)
        self.laufpunkte=toga.TextInput(style=Pack(padding=5), value=0, readonly=True)
        self.weitpunkte=toga.TextInput(style=Pack(padding=5), value=0, readonly=True)
        self.wurfpunkte=toga.TextInput(style=Pack(padding=5), value=0, readonly=True)
        self.table_box=toga.Box(style=Pack(direction=ROW, padding=5))
        self.table_box=self.generateTable()
        
    def generateTable(self):
        columns = []
        lspacer = toga.Box(style=Pack(padding=5, flex=1))
        columns.append(lspacer)
        firstCol_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        firstCol_head = toga.Label(" ", style=Pack(padding=5))
        firstCol_values = toga.Label("Werte", style=Pack(padding=5))
        firstCol_points = toga.Label("Punkte", style=Pack(padding=5))
        firstCol_Box.add(firstCol_head)
        firstCol_Box.add(firstCol_values)
        firstCol_Box.add(firstCol_points)
        columns.append(firstCol_Box)
        sprintzeit_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        sprintzeit_label = toga.Label("Sprintzeit (s)", style=Pack(padding=5))
        sprintzeit_Box.add(sprintzeit_label)
        sprintzeit_Box.add(self.sprintzeit)
        sprintzeit_Box.add(self.sprintpunkte)
        columns.append(sprintzeit_Box)
        laufzeit_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        laufzeit_Label = toga.Label("Laufzeit (min:s)", style=Pack(padding=5)) 
        laufzeit_Box.add(laufzeit_Label)
        laufzeit_Box.add(self.laufzeit)
        laufzeit_Box.add(self.laufpunkte)
        columns.append(laufzeit_Box)
        weitsprung_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        weitsprung_Label = toga.Label("Weitsprung (m)", style=Pack(padding=5))
        weitsprung_Box.add(weitsprung_Label)
        weitsprung_Box.add(self.weitsprung)
        weitsprung_Box.add(self.weitpunkte)
        columns.append(weitsprung_Box)
        wurfweite_Box = toga.Box(style=Pack(direction=COLUMN, padding=5))
        wurfweite_Label = toga.Label("Wurfweite (m)", style=Pack(padding=5))
        wurfweite_Box.add(wurfweite_Label)
        wurfweite_Box.add(self.wurfweite)
        wurfweite_Box.add(self.wurfpunkte)
        columns.append(wurfweite_Box)
        rspacer = toga.Box(style=Pack(padding=5, flex=1))
        columns.append(rspacer)
        for col in columns:
            self.table_box.add(col)
        return self.table_box
    
    def setSprintzeit(self, widget):
        try:
            time = float(widget.value.replace(',', '.'))
            if time > 0:
                widget.placeholder = str(widget.value)
                self.setSprintpunkte()
                self.evaluate(widget)
            elif time == 0.0:
                widget.placeholder = str(time)
                self.sprintpunkte.value = 0
                self.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte eine gültige Sprintzeit eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Sprintzeit eingeben!")

    def setSprintpunkte (self):
        self.sprintpunkte.value = evalSprint(self.dt.gender.value, int(self.dt.sprintdist.value), float(self.sprintzeit.value.replace(',', '.')))

    def setLaufzeit(self, widget):
        try:
            time = widget.value.split(':')
            minuten = int(time[0])
            sekunden = int(time[1])
            gesamtzeit = minuten*60 + sekunden
            if gesamtzeit >= 0 and 0<=sekunden<60:
                self.laufzeit.value = str(minuten)+":"+str(sekunden)
                widget.placeholder = str(widget.value)
                self.setLaufpunkte()
                self.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte eine gültige Laufzeit eingeben!")
        except (ValueError, IndexError):
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Laufzeit im Format min:s eingeben!")

    def setLaufpunkte(self):
        self.laufpunkte.value = evalLauf(self.dt.gender.value, int(self.laufzeit.value.split(':')[0]) * 60 + int(self.laufzeit.value.split(':')[1]))

    def setWeitsprung(self, widget):
        try:
            dist = float(widget.value.replace(',', '.'))
            if dist >= 0:
                widget.placeholder = str(dist)
                self.setWeitpunkte()
                self.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte einen gültigen Weitsprung eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Weitsprung eingeben!")

    def setWeitpunkte(self):
        self.weitpunkte.value = evalWeitsprung(self.dt.gender.value, float(self.weitsprung.value.replace(',', '.')))

    def setWurfweite(self, widget):
        try:
            dist = float((widget.value).replace(',', '.'))
            if dist >= 0:
                widget.placeholder = str(dist)
                self.setWurfpunkte()
                self.evaluate(widget)
            else:
                widget.value = widget.placeholder
                widget.window.info_dialog("Fehler", "Bitte eine gültige Wurfweite eingeben!")
        except ValueError:
            widget.value = widget.placeholder
            widget.window.info_dialog("Fehler", "Bitte eine Zahl als Wurfweite eingeben!")

    def setWurfpunkte(self):
        self.wurfpunkte.value = evalWurf(self.dt.gender.value, int(self.dt.wurfgewicht.value), float(self.wurfweite.value.replace(',', '.')))

    def evaluate(self, widget):
        # print("test")
        punkte = [int(self.sprintpunkte.value), int(self.laufpunkte.value), int(self.weitpunkte.value), int(self.wurfpunkte.value)]
        gesamtpunkte = sum(punkte)-min(punkte)  # niedrigste Punktzahl wird gestrichen
        age = int(self.dt.year.value) - int(self.dt.yearOfBirth.value)
        urkunde = getUrkunde(age, self.dt.gender.value, gesamtpunkte)
        self.button_box.label_evaluate.text = f"{gesamtpunkte} Punkte: '{urkunde}'"

    def clear(self, widget):
        self.sprintzeit.value = "0.0"
        self.sprintzeit.placeholder = "0.0"
        self.sprintpunkte.value = "0"
        self.laufzeit.value = "0:0"
        self.laufpunkte.value = "0"
        self.laufzeit.placeholder = "0:0"
        self.weitsprung.value = "0.0"
        self.weitsprung.placeholder = "0.0"
        self.weitpunkte.value = "0"
        self.wurfpunkte.value = "0"
        self.wurfweite.value = "0.0"
        self.wurfweite.placeholder = "0.0"
        self.dt.year.value = "2025"
        self.dt.yearOfBirth.value = "2012"
        self.dt.gender.value = "w"
        self.button_box.label_evaluate.text = "0 Punkte: 'Teilnehmerurkunde'"
        self.dt.evalLaufdistanz()
        self.dt.evalSprintdistanz()
        self.dt.evalWurfgewicht()

class ButtonBox():
    def __init__(self):
        self.vt : ValuesTable
        self.button_box = toga.Box()      
    
    def setFunctions(self, vt: ValuesTable):
        self.vt = vt
        #self.button_evaluate = toga.Button("auswerten", on_press=self.vt.evaluate, style=Pack(padding=6, flex=1))
        self.label_box = toga.Box()
        self.label_evaluate = toga.Label("0 Punkte: 'Teilnehmerurkunde'", style=Pack(padding=5))
        self.button_clear = toga.Button("Werte löschen", on_press=self.vt.clear, style=Pack(padding=6, flex=1))
        #self.button_box.add(self.button_evaluate)
        self.label_box.add(toga.Box(style=Pack(flex=2)))  # Spacer
        self.label_box.add(self.label_evaluate)
        self.label_box.add(toga.Box(style=Pack(flex=2)))  # Spacer
        self.button_box.add(self.label_box)
        self.clear_box=toga.Box()
        self.clear_box.add(toga.Box(style=Pack(flex=2)))  # Spacer
        self.clear_box.add(self.button_clear)
        self.button_box.add(self.clear_box)
        self.button_box.style.update(direction=COLUMN, padding=5, flex=1)
