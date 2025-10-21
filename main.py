import tkinter as tk
from tkinter import simpledialog, messagebox
from utils import load_db, save_db, generate_password, is_strong

DB_FILE = "db.json.enc"
db = load_db(DB_FILE)

def add_entry():
    site = simpledialog.askstring("Site", "Nom du site / service:")
    if not site: return
    user = simpledialog.askstring("Username", "Nom d'utilisateur:")
    if not user: return
    pw_choice = messagebox.askyesno("Générer mot de passe", "Générer un mot de passe fort automatiquement ?")
    if pw_choice:
        password = generate_password()
    else:
        password = simpledialog.askstring("Password", "Mot de passe:", show='*')
        if not password:
            return
    db[site] = {"user": user, "password": password}
    save_db(db, DB_FILE)
    messagebox.showinfo("Ajouté", f"Mot de passe pour {site} ajouté.")
    refresh_list()

def show_password():
    sel = listbox.curselection()
    if not sel:
        return
    site = list(db.keys())[sel[0]]
    info = db[site]
    messagebox.showinfo(f"{site}", f"Utilisateur: {info['user']}\nMot de passe: {info['password']}")

def refresh_list():
    listbox.delete(0, tk.END)
    for site in db.keys():
        listbox.insert(tk.END, site)

def delete_entry():
    sel = listbox.curselection()
    if not sel: return
    site = list(db.keys())[sel[0]]
    if messagebox.askyesno("Confirmer", f"Supprimer {site} ?"):
        del db[site]
        save_db(db, DB_FILE)
        refresh_list()

# GUI
root = tk.Tk()
root.title("Gestionnaire de mots de passe sécurisé")
root.geometry("400x400")

frame = tk.Frame(root)
frame.pack(padx=10, pady=10, fill="both", expand=True)

listbox = tk.Listbox(frame)
listbox.pack(fill="both", expand=True)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)
tk.Button(btn_frame, text="Ajouter", command=add_entry).pack(side="left", padx=5)
tk.Button(btn_frame, text="Afficher", command=show_password).pack(side="left", padx=5)
tk.Button(btn_frame, text="Supprimer", command=delete_entry).pack(side="left", padx=5)

refresh_list()
root.mainloop()
