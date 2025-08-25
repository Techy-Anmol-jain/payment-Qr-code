import qrcode
upi_id = input("Enter your UPI Id : ")

phonepe_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
paytm_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
google_pay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"

phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")

phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show() 
# 1. Install PIP install qrcode
# 2. PIP Install pillow 
# 3. import qrcode library
# 4. input upi id from user
# 5. create url by making url name variable which stores whole payment information.
# 6. create qr code generator with the help of (qrcode.make)
# 7. then we have to give the save option for easily access by user later
# 8 then last we have to show the qrcode to user 
