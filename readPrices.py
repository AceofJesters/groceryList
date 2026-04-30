import pandas

def readPrices():
    try :
        df = pandas.read_excel('groceryPrices.xlsx')
    except FileNotFoundError:
        print("that file isn't real mate")
    except ModuleNotFoundError:
        print("you're trying to import something that's not real")
    except:
        print("you fucked something up <3")
