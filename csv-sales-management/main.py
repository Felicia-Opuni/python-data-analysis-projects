import csv


#Creates a List to hold the calculated revenue
def calculate_transaction_revenue(quantities,prices):
    revenues = [quantity * price for quantity,price in zip(quantities,prices)]
    return revenues


#Calculates the total revenue
def calculate_total_revenue(generating_revenue):
    if not generating_revenue:
        print("The revenue is empty, try again later")
        return 0
    total_revenue = sum(generating_revenue)
    return total_revenue


#Calculates the average revenue
def calculate_average_revenue(generating_revenue):

    if not generating_revenue:
        
        return None
    total_revenue = sum(generating_revenue)
    avg_revenue = total_revenue/len(generating_revenue)
    return round(avg_revenue,2)


#Highest revenue
def find_highest_revenue(generating_revenue):
    if not generating_revenue:
        
        return None
    highest_transaction = max(generating_revenue)
    return highest_transaction


#Lowest revenue
def find_lowest_revenue(generating_revenue):
    if not generating_revenue:
        
        return None
    lowest_transaction = min(generating_revenue)
    return lowest_transaction


#Revenue by product
def calculate_revenue_by_product(sales,generating_revenue):
    product_revenue = {}

    for sale,revenue in zip(sales,generating_revenue):
        product = sale[1]
        product_revenue[product] = product_revenue.get(product,0) + revenue

    return product_revenue


#Revenue by region
def calculate_revenue_by_region(sales,generating_revenue):
    region_revenue = {}

    for sale,revenue in zip(sales,generating_revenue):
        region = sale[4]
        region_revenue[region] = region_revenue.get(region,0) + revenue

    return region_revenue
        
        

#Quantity grouped by product
def calculate_quantity_by_product(sales):
    product_quantity = {}

    if not sales:
        print("Empty sales records")
        return {}
    for sale in sales:
        
        product = sale[1]
        quantity = int(sale[2]) if sale[2] else 0

        product_quantity[product] = product_quantity.get(product,0) + quantity

    return product_quantity


def save_product_revenue_report(product_revenue):
    with open("sales_report.csv","w",newline = "") as file:
        writer = csv.writer(file)
        writer.writerow(["Product","Revenue"])

        product_revenue_list = []
        for key,value in product_revenue.items():
            product_revenue_list.append([key,value])
            
        writer.writerows(product_revenue_list)


def save_region_revenue_report(region_revenue):
    with open("sales_report.csv","a",newline = "") as file:
        writer = csv.writer(file)
        writer.writerow(["Revenue By Region"])
        writer.writerow(["Region","Revenue"])

        region_revenue_list = []
        for key,value in region_revenue.items():
            region_revenue_list.append([key,value])
        writer.writerows(region_revenue_list)


def save_general_sales_summary(generating_revenue):

    with open("sales_report.csv","a",newline = "") as file:
        writer = csv.writer(file)
        writer.writerow(["General Sales Summary"])
        writer.writerow(["Metric","Value"])
        writer.writerow(["Total revenue",calculate_total_revenue(generating_revenue)])
        writer.writerow(["Number of transaction",len(generating_revenue)])
        writer.writerow(["Average revenue",calculate_average_revenue(generating_revenue)])
        writer.writerow(["Highest transaction",find_highest_revenue(generating_revenue)])
        writer.writerow(["Lowest transaction",find_lowest_revenue(generating_revenue)])


#Main Function
def main():
    #Reads the sales.csv file
    with open("sales.csv", "r") as file:
        reader = csv.reader(file)

        next(reader) #skip the header row
        sales = []        
        for row in reader:            
            sales.append(row)
    

    #Generate the Quantity List
    quantities = []
    for sale in sales:
        if sale[2] == "":
            quantities.append(0)
            print("The intended value to turn to integer is empty or null ")
        else:
            int_sale = int(sale[2])
            quantities.append(int_sale)

    #Generate the Prices List
    prices = []
    for sale in sales:
        if sale[3] == "":
            prices.append(0)        
        else:
            int_price = int(sale[3])
            prices.append(int_price)


     #Calls the calculate_transaction_revenue
    generating_revenue = calculate_transaction_revenue(quantities,prices)
    
    #Calls the calculate_revenue_by_product
    product_revenue = calculate_revenue_by_product(sales,generating_revenue)

    #Calls the calculate_revenue_by_region
    region_revenue = calculate_revenue_by_region(sales,generating_revenue)

    print("Total revenue: ",calculate_total_revenue(generating_revenue))
    print("Number of transaction",len(generating_revenue))
    print("Average revenue per transaction: ",calculate_average_revenue(generating_revenue))
    print("Highest transaction:",find_highest_revenue(generating_revenue))
    print("Lowest transaction:",find_lowest_revenue(generating_revenue))


    print(product_revenue)
    print(region_revenue)
    print(calculate_quantity_by_product(sales))
    save_product_revenue_report(product_revenue)
    save_region_revenue_report(region_revenue)
    save_general_sales_summary(generating_revenue)
    
    





if __name__ == "__main__":
    main()





