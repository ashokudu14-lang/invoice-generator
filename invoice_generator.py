import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# === YOUR BUSINESS DETAILS (edit these) ===
YOUR_NAME = "Ashok Peddapuram"
YOUR_EMAIL = "yourlucky @email.com"
YOUR_PHONE = "+91 9392966198"
YOUR_CITY = "Hyderabad, India"

def get_next_invoice_number():
    counter_file = os.path.join(SCRIPT_DIR, "invoice_counter.txt")
    if os.path.exists(counter_file):
        with open(counter_file, "r") as f:
            number = int(f.read().strip()) + 1
    else:
        number = 1
    with open(counter_file, "w") as f:
        f.write(str(number))
    return number

def generate_invoice(customer_name, customer_email, customer_address, items, tax_percent=18):
    invoice_number = get_next_invoice_number()
    date_str = datetime.now().strftime("%d %B %Y")
    filename = os.path.join(SCRIPT_DIR, f"Invoice_{invoice_number:03d}.pdf")

    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    # --- Header background ---
    c.setFillColor(colors.HexColor("#2C3E50"))
    c.rect(0, height - 60*mm, width, 60*mm, fill=True, stroke=False)

    # --- Your name / brand ---
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 22)
    c.drawString(15*mm, height - 25*mm, YOUR_NAME)

    c.setFont("Helvetica", 9)
    c.drawString(15*mm, height - 33*mm, YOUR_EMAIL)
    c.drawString(15*mm, height - 39*mm, YOUR_PHONE)
    c.drawString(15*mm, height - 45*mm, YOUR_CITY)

    # --- Invoice title + number ---
    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(colors.HexColor("#ECF0F1"))
    c.drawRightString(width - 15*mm, height - 25*mm, "INVOICE")
    c.setFont("Helvetica", 10)
    c.drawRightString(width - 15*mm, height - 33*mm, f"Invoice No: #{invoice_number:03d}")
    c.drawRightString(width - 15*mm, height - 39*mm, f"Date: {date_str}")

    # --- Bill To section ---
    c.setFillColor(colors.HexColor("#2C3E50"))
    c.setFont("Helvetica-Bold", 10)
    c.drawString(15*mm, height - 75*mm, "BILL TO:")
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(15*mm, height - 83*mm, customer_name)
    c.setFont("Helvetica", 10)
    c.drawString(15*mm, height - 90*mm, customer_email)
    c.drawString(15*mm, height - 97*mm, customer_address)

    # --- Table Header ---
    table_top = height - 115*mm
    c.setFillColor(colors.HexColor("#2C3E50"))
    c.rect(15*mm, table_top - 8*mm, width - 30*mm, 8*mm, fill=True, stroke=False)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(18*mm, table_top - 5.5*mm, "Description")
    c.drawRightString(width - 65*mm, table_top - 5.5*mm, "Qty")
    c.drawRightString(width - 40*mm, table_top - 5.5*mm, "Unit Price")
    c.drawRightString(width - 15*mm, table_top - 5.5*mm, "Amount")

    # --- Table Rows ---
    subtotal = 0
    row_y = table_top - 8*mm
    for i, item in enumerate(items):
        row_y -= 9*mm
        bg_color = colors.HexColor("#F2F3F4") if i % 2 == 0 else colors.white
        c.setFillColor(bg_color)
        c.rect(15*mm, row_y - 2*mm, width - 30*mm, 9*mm, fill=True, stroke=False)

        amount = item["qty"] * item["price"]
        subtotal += amount

        c.setFillColor(colors.black)
        c.setFont("Helvetica", 10)
        c.drawString(18*mm, row_y + 3*mm, item["description"])
        c.drawRightString(width - 65*mm, row_y + 3*mm, str(item["qty"]))
        c.drawRightString(width - 40*mm, row_y + 3*mm, f"Rs.{item['price']:,.2f}")
        c.drawRightString(width - 15*mm, row_y + 3*mm, f"Rs.{amount:,.2f}")

    # --- Totals ---
    totals_y = row_y - 15*mm
    tax_amount = subtotal * (tax_percent / 100)
    total = subtotal + tax_amount

    c.setFont("Helvetica", 10)
    c.setFillColor(colors.black)
    c.drawRightString(width - 40*mm, totals_y, "Subtotal:")
    c.drawRightString(width - 15*mm, totals_y, f"Rs.{subtotal:,.2f}")

    c.drawRightString(width - 40*mm, totals_y - 8*mm, f"Tax ({tax_percent}%):")
    c.drawRightString(width - 15*mm, totals_y - 8*mm, f"Rs.{tax_amount:,.2f}")

    c.setFillColor(colors.HexColor("#2C3E50"))
    c.rect(width - 80*mm, totals_y - 20*mm, 65*mm, 10*mm, fill=True, stroke=False)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 11)
    c.drawRightString(width - 40*mm, totals_y - 15*mm, "TOTAL:")
    c.drawRightString(width - 15*mm, totals_y - 15*mm, f"Rs.{total:,.2f}")

    # --- Footer ---
    c.setFillColor(colors.HexColor("#2C3E50"))
    c.rect(0, 0, width, 20*mm, fill=True, stroke=False)
    c.setFillColor(colors.white)
    c.setFont("Helvetica", 9)
    c.drawCentredString(width/2, 12*mm, "Thank you for your business!")
    c.drawCentredString(width/2, 7*mm, f"{YOUR_EMAIL}  |  {YOUR_PHONE}")

    c.save()
    print(f"Invoice saved: {filename}")
    return filename

if __name__ == "__main__":
    print("=== Invoice Generator ===\n")

    customer_name = input("Customer Name: ").strip()
    customer_email = input("Customer Email: ").strip()
    customer_address = input("Customer Address: ").strip()
    tax = input("Tax % (press Enter for 18%): ").strip()
    tax = float(tax) if tax else 18.0

    items = []
    print("\nAdd items (press Enter on description to finish):")
    while True:
        desc = input("  Item description: ").strip()
        if not desc:
            break
        qty = int(input("  Quantity: ").strip())
        price = float(input("  Unit Price (Rs.): ").strip())
        items.append({"description": desc, "qty": qty, "price": price})

    if items:
        generate_invoice(customer_name, customer_email, customer_address, items, tax)
    else:
        print("No items added. Invoice not generated.")