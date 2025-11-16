name="python"
result=name.center(33,'*')
print(result)
# if length is odd
###
 # left_side = n-1/2
 # right_side = n+1
###

# if even left_side = n+1/2  right_side = n-1/2


invoice_no=7
customer_name="John Doe"
amount=199.99
print("="*30)
print("INVOICE".center(31))
print(f"Invoice No: INV-{str(invoice_no).rjust(5,'0')}".center(31))
print(f"Customer: {customer_name.title()}".center(31))
print(f"Amount: ${amount}".center(31))
print('='*30)


receipt_no=45
date="10-Nov-2025"
cashier="Alice Smith"

print("="*40)
print("CASH RECEIPT".center(40))
print(f"Receipt No: RCP-{str(receipt_no).rjust(5,'0')}".center(40))
print(f"Date: {date}".center(40))
print(f"Cashier: {cashier.title()}".center(40))
print("="*40)

ticket_no=12007
movie="inception"
seat="f-12"
show_time="07:30 PM"

print("*"*50)
print("MOVIE TICKET".center(50))
print(f"Ticket: TKT-{str(ticket_no).rjust(1,'0')}".center(50))
print(f"Movie: {movie.title()}".center(50))
print(f"Seat: {seat.upper()}".center(50))
print(f"Time: {show_time}".center(50))
print("*"*50)
