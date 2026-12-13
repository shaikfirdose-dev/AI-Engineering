# raw_price = input()
# raw_quantity = input()
# raw_discount = input()

# price = float(raw_price)
# quantity = int(raw_quantity)
# discount = float(raw_discount)

# total_cost = price * quantity

# if discount > 0:
#     total_cost = total_cost-(total_cost*discount/100)

# if total_cost is None:
#     print("Total cost has no value"+str(total_cost))

# print(total_cost)   

# print("==========================================================")
# def generate_llm_prompt():

#     system_role = input().upper().strip()
#     user_query = input().strip().capitalize()
#     temperature = float(input())

#     result = f"{system_role} | Query: {user_query} | Temperature: {temperature}"
#     print(result)

# generate_llm_prompt()    

# print("==========================================================")

import time

responses = [500,502,503,200,400,404, None]

for response in responses:
    
    if response >= 500:
        print("Server error Retrying: " + str(response))
        time.sleep(2)
    elif response >= 400:
        print("Fatal error: " + str(response))
        break
    elif response >= 200:
        print("Success: " + str(response))    
        break
    else:
        print("Response has no value: " + str(response)) 
        pass   
