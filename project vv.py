import requests
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import os
import csv
# Function to analyze footprint
def analyze_footprint():
    user = entry.get()

    if user == "":
        messagebox.showwarning("Error", "Enter username or email")
        # List of websites to check username
        websites = { "Instagram": "https://www.instagram.com/{}",
                     "Twitter": "https://www.twitter.com/{}",
                     "FaceBook": "https://www.facebook.com/{}",
                     "LinkedIn": "https://www.linkedin.com/user/{}"}       

    platforms = ["Instagram", "Twitter", "Facebook", "LinkedIn"]
    presence = [1, 1, 1, 1]  # 1 = Found, 0 = Not Found

    breaches = 0
    mentions = 4

    # Display text report
    report = f"""
Report for: {user}

Social Media:
Instagram: Found
Twitter: Found
Facebook:  Found
LinkedIn: Found

Data Breaches: {breaches}
Public Mentions: {mentions}
"""
    output.delete("1.0", tk.END)
    output.insert(tk.END, report)
    file_exists = os.path.isfile("digital_footprint_data.csv")

    with open("digital_footprint_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        
        if not file_exists:
            writer.writerow(["User", "Instagram", "Twitter", "Facebook", "LinkedIn", "Data Breaches", "Public Mentions"])
        
        writer.writerow([user, "Found", "Found", "Not Found", "Found", breaches, mentions])
    # Plot graph
    plt.figure()
    plt.bar(platforms, presence)
    plt.title("Social Media Presence")
    plt.xlabel("Platforms")
    plt.ylabel("Presence (1=Yes, 0=no)")
    plt.show()


# GUI setup
root = tk.Tk()
root.title("Digital Footprint Analyzer")
root.geometry("500x500")
root.config(bg="#2c3e50")

# Title
tk.Label(root, text="Digital Footprint Analyzer",
         font=("Arial", 16, "bold"),
         bg="#2c3e50", fg="white").pack(pady=10)

# Entry
entry = tk.Entry(root, width=35, font=("Arial", 12))
entry.pack(pady=10)

# Button
tk.Button(root, text="Analyze",
          command=analyze_footprint,
          bg="#1abc9c", fg="white",
          font=("Arial", 12, "bold")).pack(pady=10)

# Output
output = tk.Text(root, height=15, width=55)
output.pack(pady=10)

root.mainloop()

