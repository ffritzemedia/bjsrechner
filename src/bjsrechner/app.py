"""
Eine kleine RechenApp für die Bundesjugendspiele an der Wilhelm-Raabe-Schule.
"""

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from resources.eval import *
from resources.tables import DataTable, ValuesTable, ButtonBox


class BJScalc(toga.App):
    
    def startup(self):

        dataTable = DataTable()
        valuesTable = ValuesTable(dataTable)
        valuesTable.table_box.style.update(background_color="#BEBEFF")        
        button_box = ButtonBox()
        button_box.setFunctions(valuesTable) # button_box vollständig initialisieren
        valuesTable.button_box = button_box # verknüpfung der Objekte
        dataTable.vt = valuesTable # verknüpfung der Objekte
       
        main_box = toga.Box()
        
        header = toga.Label("Bundesjugendspiele RechenApp", style=Pack(padding=10))
        
        main_box.add(header)
        # main_box.add(toga.Label("Willkommen zur RechenApp!", style=Pack(padding=10)))
        # main_box.add(toga.Label("Bitte geben Sie die Daten ein:", style=Pack(padding=10)))
        main_box.add(dataTable.table_box)
        main_box.add(valuesTable.table_box)
        main_box.add(button_box.button_box)
        main_box.style.update(direction=COLUMN, padding=5, flex=1)

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()


def main():
    return BJScalc()
