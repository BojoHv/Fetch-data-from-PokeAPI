Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
import requests
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from io import BytesIO
 
def get_pokemon_data(pokemon):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon.lower()}"
    response = requests.get(url)
    if response.status_code != 200:
        return None

    data = response.json()
    return {
        "name": data["name"].capitalize(),
        "id": data["id"],
        "height": data["height"] / 10,
        "weight": data["weight"] / 10,
        "types": [t["type"]["name"].capitalize() for t in data["types"]],
        "stats": {s["stat"]["name"].capitalize(): s["base_stat"] for s in data["stats"]},
        "image": data["sprites"]["front_default"]
    }

def show_pokemon():
    pokemon = entry.get().strip()
    data = get_pokemon_data(pokemon)

    if not data:
        messagebox.showerror("Error", "Pokemon not found. Try another name or ID.")
        return

    info_text.set(
        f"Name: {data['name']}\n"
        f"ID: {data['id']}\n"
        f"Height: {data['height']} m\n"
        f"Weight: {data['weight']} kg\n"
        f"Types: {', '.join(data['types'])}\n\n"
        "Stats:\n" +
        "\n".join([f"{k}: {v}" for k, v in data['stats'].items()])
    )

    # Load and show image
    if data["image"]:
        img_response = requests.get(data["image"])
        img_data = Image.open(BytesIO(img_response.content))
        img_data = img_data.resize((120, 120))
        img = ImageTk.PhotoImage(img_data)
        img_label.config(image=img)
        img_label.image = img

root = tk.Tk()
root.title("Pokedex Lite")
root.geometry("400x500")

tk.Label(root, text="Enter Pokemon name or ID:", font=("Arial", 12)).pack(pady=10)
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)
tk.Button(root, text="Search", font=("Arial", 12), command=show_pokemon).pack(pady=10)

info_text = tk.StringVar()
info_label = tk.Label(root, textvariable=info_text, font=("Arial", 11), justify="left")
info_label.pack(pady=10)

img_label = tk.Label(root)
img_label.pack(pady=10)

