import List

def landUser(ShoppingList):
    # greet user
    print("Hello, I am Shoppy, your grocery list making companion :)")
    print("How can I help you today?")
    print("For a list of all the things I can do, type '(h)elp'")

    navigateUser(ShoppingList)

def navigateUser(ShoppingList):
    validInstruction = False
    while not validInstruction:
        validInstruction = False

        # get user input
        instruction = input()

        # run appropriate command
        validInstruction = True
        match instruction:
            case "a" | "add":
                ShoppingList.add()
                break
            case "b" | "budget":
                ShoppingList.budget()
                break
            case "e" | "exit":
                exit()
                break
            case "h" | "help":
                help()
            case "p" | "print":
                ShoppingList.printList()
                break;
            case "r" | "remove":
                ShoppingList.remove()
            case "s" | "summarise" | "summarize":
                ShoppingList.summarise()
            case _:
                validInstruction = False
                print("I didn't understand that instruction :(")
                print("To see what I can do, type '(h)elp'.")
                print("How can I help you today?")

            # implement later:
                # - (m)ake list: user will write out a list of things they want to buy
                # - (t)ax toggle: toggle whether or not to account for tax


def exit():
    print("Thank you for letting me help you create your shopping list!")


def help():
    #todo: write help message
    print("It sure would be cool if Basil had written out the help message, huh")