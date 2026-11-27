#Chloe.Zappala      #12296454
class Supplies:                                                                         #Class is defined as 'Supply_Item'
    def __init__(item_name: str, recieved: int, distributed: int):
        
        def remaining(self) -> int:                                                      
            return self.received - self.distributed                                      #Completes 'Received - Distributed' for later use

def process_supply_data(filepath: str) -> list[Supplies]:
    supply_items = []                                                                    #Starts new list 
    try:                                                                                 #Start of 'try' loop. This loop opens the file unless there is an error present
        with open(filepath, 'r') as file:                                                #Opens file in 'read' mode
            for line in file:                                                            #Start of 'for' loop. 'For' loop does eveything in the loop one by one until there is no more items on the list
                parts = line.split(',')                                                  #Splits items (supplies) when theres a coma. This helps the code know what is the recieved and distributed number
                item_name = parts[0].strip()                                             #Finds item name. Python starts counting from 0, not 1. The first item in the text file is the item name        
                received = int(parts[1].strip())                                         #How many items were received. The second item in the text file is the item received amount
                distributed = int(parts[2].strip())                                      #How many items were distributed. The third item in the text file is the item distributed amount 
                supply_items.append(Supplies(item_name, received, distributed))          #'Supply items' from line 8. e.g Item name:Water, Received:60. Distributed:40
    
    except FileNotFoundError:                                                            #If error 'filenotfound' is flagged the 'try' loop is 'broken' as the code is within the 'try' loop 
        print(f"Error, file not found")                                                  #An error is shown
        return [] 

def display_supplies(supply_items: list[Supplies]):
    print(f"{'Item':<15} {'Received':>10} {'Distributed':>12} {'Remaining':>15}")        #:<15 creates distance between the columns. This distance is set and will not change even if the words/numbers are larger or smaller
    print("--------------------------------------------------------------------")        #Prints spacer
    for item in supply_items:                                                            #Start of 'for' loop. Looks at every item in file
        remaining = item.remaining()                                                     #Items left over are stored as 'remaining' (variable)
        display_remaining = str(remaining)                                               #Displays remaining stock as readable text (numebrs or words)
        if remaining < 0:                                                                #If there is LESS (<) then zero items left
            display_remaining = "Error, less then 0 supplies"                            #'Less then error' is displayed
        print(f"{item.item_name:<10} {item.recieved:>10} {item.distributed:>10} {display_remaining:>10}")    #Prints the item name and recieved/distrubuted amount under the headings with spaces between each.

if __name__ == "__main__":
    Supplies = 'supplies.txt'                                                            #'Supplies' is variable name, 'supplies.text' is the file
    processed_items = process_supply_data(Supplies)                                      #Makes the program displayable 
    display_supplies(processed_items)                                                    #Displays the supplies in line 21 (function)