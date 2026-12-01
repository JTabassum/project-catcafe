
import tkinter as tk

def clothes(root, show_outfit, animal, top="Hoodie"):
    root.title("Choose Your Clothes!")
    root.geometry("300x400")

    tops = ["Hoodie", "Apron", "T-Shirt"]
    top = top.split(" and ", 1)[0]

    selected = {"top": top}
    history = []
    
    top_index = [tops.index(top)]

    clothes_files = {
        ("Calico", "Hoodie"): "cal_in_hoodie.png",
        ("Calico", "Apron"): "cal_in_apron.png",
        ("Calico", "T-Shirt"): "cal_in_t.png",
        ("Siamese", "Hoodie"): "sia_in_hoodie.png",
        ("Siamese", "Apron"): "sia_in_apron.png",
        ("Siamese", "T-Shirt"): "sia_in_t.png",
        ("Ginger", "Hoodie"): "ginger_in_hoodie.png",
        ("Ginger", "Apron"): "ginger_in_apron.png",
        ("Ginger", "T-Shirt"): "ginger_in_t.png",
    }
    cats = {
            ("Calico"): "cal.png",
            ("Siamese"): "sia.png",
            ("Ginger"): "ginger.png",
        }
    
    photo = tk.PhotoImage(file=cats[(animal)])
    
    label = tk.Label(root, text="Choose Your Outfit!", font=("Times New Roman", 15))
    label.grid(row=0, column=0, columnspan=3, pady=10)
    
    clothes_label = tk.Label(root, text=top, font=("Times New Roman", 15))
    clothes_label.grid(row=1, column=0, columnspan=3)
    
    character = tk.Label(root, image=photo)
    setattr(character, "image", photo)
    character.grid(row=2, column=1)
    
    def update():
        current_top = tops[top_index[0]]
        new_photo = tk.PhotoImage(file=clothes_files[(animal, current_top)])
        character.configure(image=new_photo)
        setattr(character, "image", new_photo)
        clothes_label.config(text=current_top)

    def previous():
        history.append(tops[top_index[0]])
        top_index[0] = (top_index[0] - 1) % len(tops)
        update()

    def next():
        history.append(tops[top_index[0]])
        top_index[0] = (top_index[0] + 1) % len(tops)
        update()


    def finish_outfit():
        left_button.grid_remove()
        right_button.grid_remove()
        done_button.grid_remove()
        character.grid_remove()  # ADD THIS
        clothes_label.grid_remove()  # ADD THIS
        label.grid_remove()  # ADD THIS
        selected["top"] = tops[top_index[0]]
        show_outfit(selected["top"])

    left_button = tk.Button(root, text="←", command=previous)
    right_button = tk.Button(root, text="→", command=next)
    done_button = tk.Button(root, text="Done", command=finish_outfit)

    left_button.grid(row=2, column=0)
    right_button.grid(row=2, column=2)

    done_button.grid(row=3, column=2, pady=10) 
