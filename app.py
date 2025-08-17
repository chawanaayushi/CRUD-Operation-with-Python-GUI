from pymongo import MongoClient

# connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["movieDB"]
collection = db["movies"]

print("✅ Connected to MongoDB!")
import tkinter as tk
from tkinter import messagebox

# GUI window
root = tk.Tk()
root.title("Movie Store - CRUD App")
root.geometry("500x400")

# Labels & Entry boxes
tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root)
title_entry.pack()

tk.Label(root, text="Genre").pack()
genre_entry = tk.Entry(root)
genre_entry.pack()

tk.Label(root, text="Year").pack()
year_entry = tk.Entry(root)
year_entry.pack()

tk.Label(root, text="Rating").pack()
rating_entry = tk.Entry(root)
rating_entry.pack()
# CREATE
def add_movie():
    title = title_entry.get()
    genre = genre_entry.get()
    year = int(year_entry.get())
    rating = float(rating_entry.get())

    collection.insert_one({"title": title, "genre": genre, "year": year, "rating": rating})
    messagebox.showinfo("Success", "Movie Added!")

# READ
def view_movies():
    items = collection.find()
    data = ""
    for item in items:
        data += f"{item['title']} - {item['genre']} ({item['year']}) - Rating: {item['rating']}\n"
    messagebox.showinfo("Movies List", data if data else "No movies found.")

# UPDATE
def update_movie():
    title = title_entry.get()
    new_rating = float(rating_entry.get())
    collection.update_one({"title": title}, {"$set": {"rating": new_rating}})
    messagebox.showinfo("Updated", "Rating Updated!")

# DELETE
def delete_movie():
    title = title_entry.get()
    collection.delete_one({"title": title})
    messagebox.showinfo("Deleted", "Movie Deleted!")
tk.Button(root, text="Add", command=add_movie).pack(pady=5)
tk.Button(root, text="View", command=view_movies).pack(pady=5)
tk.Button(root, text="Update", command=update_movie).pack(pady=5)
tk.Button(root, text="Delete", command=delete_movie).pack(pady=5)

root.mainloop()
