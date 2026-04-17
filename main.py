from __future__ import print_function, unicode_literals
import csv
import re
import cmd
import unicodedata

try:
    from collections.abc import Mapping
except ImportError:
    from collections import Mapping
from PyInquirer import prompt
from examples import custom_style_2

cli = cmd.Cmd()

filename = "WG_TIERLIST.csv"

countries = ["United States", "United Kingdom", "France", "West Germany", "Canada", "Denmark", "Sweden", "Norway",
             "ANZAC", "Japan", "South Korea", "The Netherlands", "Israel", "South Africa", "East Germany",
             "Soviet Union", "Poland", "Finland", "Yugoslavia", "Czechoslavakia", "China", "North Korea"]

coalitions = {"BLUFOR": ["United States", "United Kingdom", "France", "West Germany", "Canada", "Denmark", "Sweden",
                         "Norway", "ANZAC", "Japan", "South Korea", "The Netherlands", "Israel", "South Africa"],
              "EUROCORPS": ["France", "West Germany"],
              "SCANDINAVIA": ["Denmark", "Sweden", "Norway"], "COMMONWEALTH": ["United Kingdom", "Canada", "ANZAC"],
              "BLUE DRAGONS": ["Japan", "South Korea"], "LANDJUT": ["Denmark", "West Germany"],
              "NORAD": ["United States", "Canada"], "DUTCH-GER CORPS": ["West Germany", "The Netherlands"],
              "REDFOR": ["East Germany", "Soviet Union", "Poland", "Finland", "Yugoslavia", "Czechoslavakia", "China",
                         "North Korea"], "EASTERN BLOCK": ["Poland", "Czechoslavakia", "East Germany"],
              "RED DRAGONS": ["China", "North Korea"], "BALTIC FRONT": ["Poland", "Finland"],
              "ENTENTE": ["Czechoslavakia", "Yugoslavia"], "":[]}

tabs = ["LOG", "INF", "SUP", "TNK", "REC", "VHC", "HEL", "PLA"]


def strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s)
                   if unicodedata.category(c) != 'Mn')


def validate(i, t, minimum, maximum):  # input, type, length
    if t == int:
        try:
            i = int(i)
        except:
            print(" Wrong Data Type!")
            return True
        if minimum > i or maximum < i:
            print("\n Incorrect Length!")
            return True
    elif t == str:
        x = len(i)
        if not ((minimum <= x) and (maximum >= x)):
            print("\n Incorrect Length!")
            return True
    else:
        return False


def search(name):
    csv_file = csv.DictReader(open(filename, "r"), delimiter=",")
    for row in csv_file:
        searchresult = re.search(name, strip_accents(row["Name2"]), flags=re.I | re.U)
        if searchresult is not None:
            print(" {tier} | {name:^20} | {country:^15} | {tab}\n".format(name=row['Name2'], tier=row['Tier'],
                                                                          country=row['Country'], tab=row['Tab']))


def listbycountrytab(country: list, tab):  # accepts multiple countries (for coalition)
    csv_file = csv.DictReader(open(filename, "r"), delimiter=",")
    for row in csv_file:
        if row["Country"] in country and row["Tab"] in tab:
            print(" {tier} | {name:^20} | {country:^15} | {tab}\n".format(name=row['Name2'], tier=row['Tier'],
                                                                          country=row['Country'], tab=row['Tab']))


def main():  # main function
    while True:
        print('''
      ____   ___  ______ ____ ____   _  __ ____
     / __ \ / _ \/_  __//  _// __ \ / |/ // __/
    / /_/ // ___/ / /  _/ / / /_/ //    /_\ \  
    \____//_/    /_/  /___/ \____//_/|_//___/                                             
        ''')
        print("\n 1 | Search Unit Name\n 2 | List by Nation & Tab\n 3 | List by Coalition & Tab\n 0 | Exit")
        userinput = input("\n>> ")

        if validate(userinput, int, 0, 3): continue
        userinput = int(userinput)

        if userinput == 0:
            exit()

        elif userinput == 1:  # search function
            while userinput != "0":
                userinput = input("\nEnter Unit Name: (0 to return)\n>> ")
                if userinput == "0": continue
                if validate(userinput, str, 3, 50): print(" Enter at least 3 characters to search!"); continue
                search(userinput)

        elif userinput == 2:  # list by nation tab
            print('''         
      _____ ____   __  __ _  __ ______ ___   ____ ____ ____
     / ___// __ \ / / / // |/ //_  __// _ \ /  _// __// __/
    / /__ / /_/ // /_/ //    /  / /  / , _/_/ / / _/ _\ \  
    \___/ \____/ \____//_/|_/  /_/  /_/|_|/___//___//___/                                           
            ''')

            # Select Country
            while userinput != "0":
                # Print Countries here
                for i in range(0, len(countries), 2):
                    print(" {i1:>2} | {c1:^15}    {i2:>2} | {c2:^15} ".format(i1=i + 1, i2=i + 2, c1=countries[i],
                                                                              c2=countries[i + 1]))
                userinput = input("\nSelect Country: (0 to return)\n>> ")
                if userinput == "0": continue
                if validate(userinput, int, 1, len(countries)): continue
                userinput = int(userinput)
                selectedcountry = countries[userinput - 1]

                print(''' 
     ______ ___    ___   ____
    /_  __// _ |  / _ ) / __/
     / /  / __ | / _  |_\ \  
    /_/  /_/ |_|/____//___/  
                ''')
                # Select Tab
                while userinput != "0":
                    for i in range(0, len(tabs), 2):
                        print(" {i1:>2} | {t1:^3}    {i2:>2} | {t2:^3} ".format(i1=i + 1, i2=i + 2, t1=tabs[i],
                                                                                t2=tabs[i + 1]))
                    userinput = input("\nSelect Tab: (0 to return)\n>> ")
                    if userinput == "0": continue
                    if validate(userinput, int, 1, len(tabs)): continue
                    userinput = int(userinput)
                    selectedtab = tabs[userinput - 1]
                    listbycountrytab([selectedcountry], selectedtab)  # print results

        elif userinput == 3:

            print('''
      _____ ____   ___    __    ____ ______ ____ ____   _  __ ____
     / ___// __ \ / _ |  / /   /  _//_  __//  _// __ \ / |/ // __/
    / /__ / /_/ // __ | / /__ _/ /   / /  _/ / / /_/ //    /_\ \  
    \___/ \____//_/ |_|/____//___/  /_/  /___/ \____//_/|_//___/  
            ''')

            # Select Coalition
            while userinput != "0":
                # Print Coalitions here
                coalitionlist = list(coalitions.keys())
                for i in range(0, len(coalitionlist), 2):
                    print(" {i1:>2} | {c1:^15}    {i2:>2} | {c2:^15} ".format(i1=i + 1, i2=i + 2, c1=coalitionlist[i],
                                                                              c2=coalitionlist[i + 1]))
                userinput = input("\nSelect Coalition: (0 to return)\n>> ")
                if userinput == "0": continue
                if validate(userinput, int, 1, len(coalitionlist)-1): continue
                userinput = int(userinput)
                selectedcoalition = coalitions[coalitionlist[userinput - 1]]

                print(''' 
    ______ ___    ___   ____
   /_  __// _ |  / _ ) / __/
    / /  / __ | / _  |_\ \  
   /_/  /_/ |_|/____//___/  
                           ''')
                # Select Tab
                while userinput != "0":
                    for i in range(0, len(tabs), 2):
                        print(" {i1:>2} | {t1:^3}    {i2:>2} | {t2:^3} ".format(i1=i + 1, i2=i + 2, t1=tabs[i],
                                                                                t2=tabs[i + 1]))
                    userinput = input("\nSelect Tab: (0 to return)\n>> ")
                    if userinput == "0": continue
                    if validate(userinput, int, 1, len(tabs)): continue
                    userinput = int(userinput)
                    selectedtab = tabs[userinput - 1]
                    listbycountrytab(selectedcoalition, selectedtab)  # print results


print('''
    
     _       __ ___     ____   ______ ___     __  ___ ______   
    | |     / //   |   / __ \ / ____//   |   /  |/  // ____/   
    | | /| / // /| |  / /_/ // / __ / /| |  / /|_/ // __/      
    | |/ |/ // ___ | / _, _// /_/ // ___ | / /  / // /___      
    |__/|__//_/  |_|/_/ |_| \____//_/  |_|/_/  /_//_____/      
      ______ ____ ______ ____   __     ____ _____ ______       
     /_  __//  _// ____// __ \ / /    /  _// ___//_  __/       
      / /   / / / __/  / /_/ // /     / /  \__ \  / /          
     / /  _/ / / /___ / _, _// /___ _/ /  ___/ / / /           
    /_/  /___//_____//_/ |_|/_____//___/ /____/ /_/            
      ______ ____   ____   __                                  
     /_  __// __ \ / __ \ / /                                  
      / /  / / / // / / // /                                   
     / /  / /_/ // /_/ // /___                                 
    /_/   \____/ \____//_____/                                                                                             

''')
while True:
    main()
