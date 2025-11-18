
# Import datetime for timestamp printing
from datetime import datetime

# Import csv so we can read both CSV files
import csv

def main():
    try:
        # Print store name at the top of the receipt
        print("Inkom Emporium")
        
        # Read product catalog into a dictionary from products.csv
        products = read_dict("products.csv")
        
        # Read user order, compute subtotal and item count
        subtotal, item_count = process_request("request.csv", products)
        
        # CalculationDefine the sales tax rate
        tax_rate = 0.06
        
        # Compute sales tax amount
        sales_tax = round(subtotal * tax_rate, 2)
        
        # Compute grand total (subtotal + tax)
        total = round(subtotal + sales_tax, 2)
        
        # Print the computed totals section
        print(f"\nNumber of Items: {item_count}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax: {sales_tax:.2f}")
        print(f"Total: {total:.2f}\n")
        
        # Print the final thank you message      
        print("Thank you for shopping at the Inkom Emporium.")
                      
        # Print current date and time
        current_date_and_time = datetime.now()
        
        # Print formatted timestamp (required by assignment)
        print(f"{current_date_and_time:%a %b %d %H:%M:%S %Y}")
              
    # Handle missing file errors (products.csv or request.csv)          
    except FileNotFoundError as e:
        print("Error: missing file")
        print(e)
    
    # Handle unknow product ID in request.csv file
    except KeyError as e:
        print("Error: unknow product ID in the request.csv file")
        print(e)

 
def read_dict(filename):
    """Read the products.csv file into a dictionary.
    Key = product number
    Value = list containing product name and price
    """
    
    # Initialize empty dictionary to store products
    products = {}
    
    # Open the CSV file in text mode for reading
    with open(filename, "rt") as file:
        
        #Create a VSC reader object
        reader = csv.reader(file)
        
        # Skip the header row
        next(reader)
        
        # Read each row of the CSV file
        for row in reader:
            
            #Extract product ID (dictionary key)
            key = row[0]
            
            # Extract product name
            name = row[1]
            
            # Extract product price and convert to float
            price = float(row[2])
            
            # store name and price under the product ID key
            products[key] = [name, price]
            
    # Return populated dictionary
    return products



def process_request(filename, products):
    """Read the request.csv files and print each line
    Returns subtotal and item count. """
    
    # Running total of cost
    subtotal = 0
    
    # Running total of item quantities
    item_count = 0
    
    # Open the customer's request.csv file
    with open(filename, "rt") as file:
        
        # Create a CSV reader object
        reader = csv.reader(file)
        
        # Skip header row
        next(reader)
        
        # Process each requested item
        for row in reader:
            
            # Extract product number
            prod_num = row[0]
            
            # Extract quantity and convert to integer
            quantity = int(row[1])
        
        
            # This will intentionally raise KeyError if product does not exist 
            name, price = products[prod_num]
            
            # Print each item
            print(f"{name}: {quantity} @ {price:.2f}")
            
            # Update totals
            subtotal += price * quantity
            
            # Update item count
            item_count += quantity
        
     # Return the subtotal and item count
    return round(subtotal, 2), item_count
    
# Run the main function if this file is
if __name__ == "__main__":
    main()