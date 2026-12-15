import tkinter as tk
from PIL import Image, ImageTk
import webbrowser

def open_about_us():
    about_window = tk.Toplevel()
    about_window.title("About Us")
    about_window.geometry("1366x1010")
    about_window.configure(bg="#FFA500")
    about_window.resizable(False, False)

    
    logo_img = Image.open("./images/logo.png")  
    logo_img = logo_img.resize((200, 80), Image.LANCZOS)  
    logo_photo = ImageTk.PhotoImage(logo_img)

    logo_label = tk.Label(about_window, image=logo_photo, bg="#FFA500")
    logo_label.image = logo_photo  
    logo_label.pack(pady=20)

    title = tk.Label(about_window, text="About Reliance Smart Bazaar - Durgapur", 
                     font=("Helvetica", 20, "bold"), bg="#FFA500", fg="white")
    title.pack(pady=10)

  
    info_text = """Reliance Smart Bazaar at Durgapur, West Bengal,
is a premier shopping destination offering a wide range of products
including groceries, fashion, home essentials, and more.

📍 Location: Dreamplex Complex, City Center,
Abanindra Bithi, Near Bengal Srishti, Durgapur - 713216
📞 Contact: 1800 891 0001
🕒 Hours: Open daily from 10:00 AM to 10:00 PM
🅿 Parking: Free on-site parking available
💳 Payments: Cash, Credit/Debit Cards, Online Payments"""
    
    info_label = tk.Label(about_window, text=info_text, 
                          font=("Helvetica", 14), bg="#FFA500", fg="white", justify="left")
    info_label.pack(pady=10)

    mission_title = tk.Label(about_window, text="Our Mission", 
                             font=("Helvetica", 16, "bold"), bg="#FFA500", fg="white")
    mission_title.pack(pady=5)

    mission_text = """To provide customers with a seamless shopping experience,
offering quality products at unbeatable prices,
and ensuring customer satisfaction at every step."""
    
    mission_label = tk.Label(about_window, text=mission_text, 
                             font=("Helvetica", 13), bg="#FFA500", fg="white", justify="center")
    mission_label.pack(pady=5)

    features_title = tk.Label(about_window, text="Key Offerings", 
                              font=("Helvetica", 16, "bold"), bg="#FFA500", fg="white")
    features_title.pack(pady=5)

    features_text = """• Fresh Fruits & Vegetables
• Groceries & Daily Essentials
• Fashion & Lifestyle Products
• Home & Kitchen Essentials
• Electronics & Appliances
• Attractive Deals & Discounts"""
    
    features_label = tk.Label(about_window, text=features_text, 
                              font=("Helvetica", 13), bg="#FFA500", fg="white", justify="left")
    features_label.pack(pady=5)

    
    def open_website(event):
        webbrowser.open("https://stores.reliancesmartbazaar.com/reliance-smart-bazaar-hypermarket-abanindra-bithi-durgapur-280043/Home")

    website_label = tk.Label(about_window, text="Visit Our Website", 
                             font=("Helvetica", 13, "underline"), fg="blue", bg="#FFA500", cursor="hand2")
    website_label.pack(pady=10)
    website_label.bind("<Button-1>", open_website)

 
    def open_email(event):
        webbrowser.open("mailto:reliancesmartofficial@gmail.com")

    email_label = tk.Label(about_window, text="Contact Us: reliancesmartofficial@gmail.com", 
                           font=("Helvetica", 12, "underline"), fg="blue", bg="#FFA500", cursor="hand2")
    email_label.pack(pady=5)
    email_label.bind("<Button-1>", open_email)

    
    credits_title = tk.Label(about_window, text="Credits", 
                             font=("Helvetica", 16, "bold"), bg="#FFA500", fg="white")
    credits_title.pack(pady=10)

    credits_text = """Powered by Reliance Retail
Special thanks to our dedicated team and loyal customers."""
    
    credits_label = tk.Label(about_window, text=credits_text, 
                             font=("Helvetica", 13), bg="#FFA500", fg="white", justify="center")
    credits_label.pack(pady=5)

   
    close_btn = tk.Button(about_window, text="Close", command=about_window.destroy, 
                          font=("Helvetica", 12, "bold"), bg="white", fg="#FFA500", width=10)
    close_btn.pack(pady=20)