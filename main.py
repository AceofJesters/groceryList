from readPrices import *
from handleUser import *
from List import *

def main():
    readPrices()    #load in data from previous shopping trips
    MyShoppingList = List()
    landUser(MyShoppingList)

main()