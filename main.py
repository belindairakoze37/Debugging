import logging

def getsum():
    return 1+2+3+4+5+6+7+8+9+10

print(getsum())

try:
    #where you write the code to execute safely
    age = 5
    age.upper() #this will cause an error because age is an integer and does not have the upper method  
    
except Exception as e:
    #print(e)
    
    logging.error(e)
    #where you write the code to execute if there is an error 
    
def calculatetotal(quantity, cost_price):
    #this method returns the total of a sale
    return quantity * cost_price

print(calculatetotal(5, 35000))


def record_sale(request):
    item_id = request.POST.get("id") 
    qty = int(request.POST.get("qty"))
    item = StockItem.objects.get(id=item_id)

    # Potential issue: what if qty > item.stock_level?
    item.stock_level -= qty
    item.save()
def login(username:str,password:str):
    if (username== "Grace" and password=="gracespass"):
        return True
    
    return False


print(login("grace","gracespass"))