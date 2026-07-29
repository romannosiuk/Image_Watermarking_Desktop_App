from tkinter import *
from tkinter import filedialog, messagebox, ttk, colorchooser
from tkinter import font as tkfont
from PIL import Image, ImageDraw, ImageFont, ImageTk

window = Tk()
window.title("Watermark App")
window.geometry("900x600")
window.minsize(650, 400)

tk_image = None
canvas_preview = None
current_pil_image = None

current_color_rgb = (255, 255, 255)

available_fonts = sorted(list(set(tkfont.families())))

def open_image():
    global current_pil_image

    file_path = filedialog.askopenfilename(
        title="Select image...",
        filetypes=[
            ("Images", "*.jpg *.jpeg *.png *.webp *.bmp"),
            ("All files", "*.*"),
        ],
    )

    if not file_path:
        return

    try:
        current_pil_image = Image.open(file_path)
        window.update_idletasks()
        update_preview()

    except Exception as e:
        messagebox.showerror(
            "Error", f"Не удалось загрузить изображение:\n{e}"
        )


def choose_color():
    global current_color_rgb

    color_code = colorchooser.askcolor(title="Choose watermark color")

    if color_code[0] is not None:
        current_color_rgb = tuple(int(c) for c in color_code[0])

        color_indicator.config(background=color_code[1])

        update_preview()

def draw_watermark():
    global current_pil_image, current_color_rgb

    if current_pil_image is None:
        return None

    watermark_text = entry_text.get()
    chosen_font_name = font_combobox.get()
    position = position_combobox.get()

    try:
        chosen_size = int(size_spinbox.get())
        if chosen_size <= 0:
            chosen_size = 40
    except ValueError:
        chosen_size = 40

    final_image = current_pil_image.copy()
    draw = ImageDraw.Draw(final_image)

    try:
        font = ImageFont.truetype(chosen_font_name, size=chosen_size)
    except IOError:
        try:
            font = ImageFont.truetype("Arial", size=chosen_size)
        except IOError:
            font = ImageFont.load_default()

    img_w, img_h = final_image.size

    text_box = draw.textbbox((0, 0), watermark_text, font=font)
    text_w = text_box[2] - text_box[0]
    text_h = text_box[3] - text_box[1]

    padding = 20

    if position == "Top left":
        coord_x = padding
        coord_y = padding

    elif position == "In the center":
        coord_x = (img_w - text_w) // 2
        coord_y = (img_h - text_h) // 2

    elif position == "Bottom right":
        coord_x = img_w - text_w - padding
        coord_y = img_h - text_h - padding

    else:
        coord_x = padding
        coord_y = padding

    draw.text((coord_x, coord_y), watermark_text, fill=current_color_rgb, font=font)

    return final_image

def update_preview(*args):
    global tk_image, canvas_preview, current_pil_image

    if current_pil_image is None or canvas_preview is None:
        return

    final_image = draw_watermark()

    if final_image:
        canvas_w = canvas_preview.winfo_width()
        canvas_h = canvas_preview.winfo_height()

        if canvas_w < 10 or canvas_h < 10:
            canvas_w, canvas_h = 500, 500

        preview_image = final_image.copy()
        preview_image.thumbnail((canvas_w, canvas_h))

        tk_image = ImageTk.PhotoImage(preview_image)

        canvas_preview.delete("all")
        canvas_preview.create_image(canvas_w // 2, canvas_h // 2, anchor=CENTER, image=tk_image)

def clear_interface():
    global current_pil_image, tk_image, current_color_rgb
    current_pil_image = None
    tk_image = None
    canvas_preview.delete("all")

    text_var.set("")

    # Сбрасываем цвет на белый по умолчанию
    current_color_rgb = (255, 255, 255)
    color_indicator.config(background="white")

    if "Arial" in available_fonts:
        font_combobox.set("Arial")
    elif available_fonts:
        font_combobox.set(available_fonts[0])

    size_var.set("40")
    position_combobox.set("Top left")

def save_image():
    if current_pil_image is None:
        messagebox.showwarning("Warning", "Сначала выберите изображение!")
        return

    result_img = draw_watermark()

    if result_img is None:
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[
            ("JPEG", "*.jpg"),
            ("PNG", "*.png"),
            ("All Files", "*.*"),
        ],
    )

    if not save_path:
        return

    try:
        if save_path.endswith(".jpg") or save_path.endswith(".jpeg"):
            result_img = result_img.convert("RGB")

        result_img.save(save_path)
        messagebox.showinfo("Success", "Image Saved!")
        clear_interface()

    except Exception as e:
        messagebox.showerror("Error", f"Impossible to save file:\n{e}")

def on_resize(event):
    if current_pil_image:
        window.after_cancel(getattr(on_resize, "_after_id", ""))
        on_resize._after_id = window.after(100, update_preview)

window.columnconfigure(0, weight=0)
window.columnconfigure(1, weight=1)
window.rowconfigure(0, weight=0)
window.rowconfigure(1, weight=1)
window.rowconfigure(2, weight=0)

btn_open = ttk.Button(window, text="Select image", command=open_image)
btn_open.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

frame_controls = ttk.LabelFrame(window, text=" Настройки вотермарки ")
frame_controls.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

lbl_text = ttk.Label(frame_controls, text="Watermark text:")
lbl_text.pack(anchor="w", padx=5, pady=5)

text_var = StringVar()
text_var.trace_add("write", update_preview)

entry_text = ttk.Entry(frame_controls, textvariable=text_var)
entry_text.pack(fill="x", padx=5, pady=5)

lbl_color = ttk.Label(frame_controls, text="Watermark color:")
lbl_color.pack(anchor="w", padx=5, pady=5)

color_frame = ttk.Frame(frame_controls)
color_frame.pack(fill="x", padx=5, pady=5)

btn_choose_color = ttk.Button(color_frame, text="Choose Color...", command=choose_color)
btn_choose_color.pack(side="left", expand=True, fill="x", padx=(0, 5))

color_indicator = Label(color_frame, width=3, background="white", relief="groove")
color_indicator.pack(side="right", padx=(5, 0))

# -------------------------------

lbl_font = ttk.Label(frame_controls, text="Font:")
lbl_font.pack(anchor="w", padx=5, pady=5)

font_combobox = ttk.Combobox(
    frame_controls, values=available_fonts, state="readonly"
)
if "Arial" in available_fonts:
    font_combobox.set("Arial")
elif available_fonts:
    font_combobox.set(available_fonts[0])
font_combobox.pack(fill="x", padx=5, pady=5)
font_combobox.bind("<<ComboboxSelected>>", update_preview)

text_size_label = ttk.Label(frame_controls, text="Text size:")
text_size_label.pack(anchor="w", padx=5, pady=5)

size_var = StringVar(value="40")
size_var.trace_add("write", update_preview)

size_spinbox = ttk.Spinbox(frame_controls, from_=10, to=500, textvariable=size_var)
size_spinbox.pack(fill="x", padx=5, pady=5)

size_spinbox.bind("<<Increment>>", lambda e: window.after(1, update_preview))
size_spinbox.bind("<<Decrement>>", lambda e: window.after(1, update_preview))

lbl_position = ttk.Label(frame_controls, text="Position:")
lbl_position.pack(anchor="w", padx=5, pady=5)

position_combobox = ttk.Combobox(
    frame_controls,
    values=["Top left", "In the center", "Bottom right"],
    state="readonly",
)
position_combobox.set("Top left")
position_combobox.pack(fill="x", padx=5, pady=5)
position_combobox.bind("<<ComboboxSelected>>", update_preview)

canvas_preview = Canvas(
    window, bg=window.cget("bg"), highlightthickness=0
)
canvas_preview.grid(
    row=0, column=1, rowspan=3, padx=10, pady=10, sticky="nsew"
)
canvas_preview.bind("<Configure>", on_resize)

btn_save = ttk.Button(window, text="Save", command=save_image)
btn_save.grid(row=2, column=0, padx=10, pady=10, sticky="ew")

window.mainloop()
