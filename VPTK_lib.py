from tkinter import *

class Button(Label):
    def __init__(self, _master, command = None, *args, **kwargs):
        super().__init__(_master, bg = "#e0e0e0", fg = "#000000", *args, **kwargs)

        self.command = command

        self.bind("<ButtonPress>", self.handlePress)
        self.bind("<ButtonRelease>", self.handleRelease)
        self.bind("<Enter>", self.handleEnter)
        self.bind("<Leave>", self.handleLeave)
    
    def handlePress(self, event):
        self.configure(bg = "#c0c0c0")

    def handleRelease(self, event):
        self.configure(bg = "#d2d2d2")
        self.command()
    
    def handleEnter(self, event):
        if self["bg"] != "#c0c0c0":
            self.configure(bg = "#d2d2d2")

    def handleLeave(self, event):
        if self["bg"] != "#c0c0c0":
            self.configure(bg = "#e0e0e0")

    def set_command(self, command):
        self.command = command

class Slider(Frame):
    def __init__(self, _master, label_name: str = None, from_ = None, to = None, initial = None, *args, **kwargs):
        super().__init__(_master, bg = "#ffffff", width = 245, height = 20, *args, **kwargs)

        self.value = IntVar(value = initial)

        if label_name != None:
            self.name_label = Label(self, text = label_name, font = ("Arial", 14, "bold"), bg = "#ffffff", fg = "#000000")
            self.name_label.place(x = 2, y = 0, width = 15, height = 16)
            
        self.slider = Scale(
            self, from_ = from_, to = to, 
            orient = "horizontal", bg = "#ffffff", troughcolor = "#dddddd", 
            sliderlength = 25, sliderrelief = FLAT, showvalue = False, variable = self.value, 
            command = lambda event: self.handle_slider_change()
        )
        self.slider.place(x = 20, y = 0, width = 180)

        self.entry = Entry(self, bg = "#ffffff", fg = "#000000")
        self.entry.insert(0, self.value.get())
        self.entry.place(x = 205, y = 0, width = 35, height = 20)
        self.entry.bind("<Return>", lambda event: self.update_value())
        self.entry.bind("<FocusOut>", lambda event: self.update_value())
    
    def update_entry(self):
        self.entry.delete(0, END)
        self.entry.insert(0, self.value.get())

    def handle_slider_change(self):
        self.update_entry()
        self.event_generate("<<ValueChange>>")

    def update_value(self):
        try:
            inpValue = int(self.entry.get())

            if inpValue != self.value.get():
                if inpValue <= 255 and inpValue >= 1:
                    self.value.set(inpValue)
                    self.event_generate("<<ValueChange>>")
                else:
                    raise Exception
        except:
            self.update_entry()

class DropdownButton(Label):
    def __init__(self, _master, *args, **kwargs):
        super().__init__(_master, bg = "#dddddd", fg = "#000000", *args, **kwargs)

        self.bind("<ButtonPress>", self.handlePress)
        self.bind("<Enter>", self.handleEnter)
        self.bind("<Leave>", self.handleLeave)
        self.bind("<FocusOut>", self.handleFocusOut)
    
    def handlePress(self, event):
        if self.dropdown.winfo_ismapped() == False:
            self.configure(bg = "#c0c0c0")
            self.dropdown.place(x = self.winfo_x(), y = self.winfo_y() + self.winfo_height())

            self.focus_set()
        else:
            self.configure(bg = "#d2d2d2")
            self.dropdown.place_forget()
    
    def handleEnter(self, event):
        if self["bg"] != "#c0c0c0":
            self.configure(bg = "#d2d2d2")

    def handleLeave(self, event):
        if self["bg"] != "#c0c0c0":
            self.configure(bg = "#dddddd")

    def handleFocusOut(self, event):
        currentFocus = self.focus_get()
        all_dropdown_children = self.dropdown.winfo_children()
        for child in self.dropdown.winfo_children():
            all_dropdown_children += child.winfo_children() 

        if currentFocus != self.dropdown and currentFocus not in all_dropdown_children and currentFocus != None:
            self.dropdown.place_forget()
            self.configure(bg = "#dddddd")

    def configure_dropdown(self, dropdown: Frame):
        self.dropdown = dropdown
    
    def place_forget(self):
        super().place_forget()
        if self.dropdown.winfo_ismapped:
            self.dropdown.place_forget()

class ScrollableFrame(Frame):
    def __init__(self, _master: Frame, width: int = None, height: int = None, *args, **kwargs):
        super().__init__(_master, *args, **kwargs)

        self.width = width
        self.height = height

        self.y_scrollbar = Scrollbar(self, orient = VERTICAL)
        self.x_scrollbar = Scrollbar(self, orient = HORIZONTAL)

        self.scrollFrame = Canvas(
            self, bg = self["bg"], insertbackground = self["bg"], highlightthickness = 0, 
            yscrollcommand = self.y_scrollbar.set, xscrollcommand = self.x_scrollbar.set
            )

        self.y_scrollbar.configure(command = self.scrollFrame.yview)
        self.x_scrollbar.configure(command = self.scrollFrame.xview)

        self.scrollFrame.place(x = 0, y = 0, width = width - 15, height = height - 15)
        self.y_scrollbar.place(x = width - 15, y = 0, width = 15, height = height - 15)
        self.x_scrollbar.place(x = 0, y = height - 15, width = width - 15, height = 15)
    
    def internal_bind(self, window, window_width, window_height):
        self.internal_window = self.scrollFrame.create_window(window_width / 2, window_height / 2, window = window)

    def resize(self, width, height):
        self.width = width
        self.height = height

        self.scrollFrame.place_configure(width = width - 15, height = height - 15)

        self.y_scrollbar.place(x = self.width - 15, y = 0, width = 15, height = height - 15)
        self.x_scrollbar.place(x = 0, y = self.height - 15, width = width - 15, height = 15)


