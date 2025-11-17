print('='*30)
name='invoice'
invoice_no=7
customer='john doe'
amount=199.99
result=name.upper()
result=name.center(31)
print(result)
print(f'Invoice No: INV-{str(invoice_no).rjust(5,'0')}'.center(31))
print(f'customer:{customer.title()}'.center(31))
print(f'Amount:${(amount)}'.center(31))
print('='*30)

print('='*30)
receipt_no=45
date="10-Nov-2025"
cashier="alice smith"
print('cash receipt'.upper().center(31))
print(f'Receipt No: RCP-{str(receipt_no).rjust(5,'0')}'.center(31))
print(f'Date: {date}'.center(31))
print(f'Cashier: {cashier.title()}'.center(31))
print('='*30)

input_sentence='I love south indian movies'
print(input_sentence.title())



