from tkinter import *
from VPTK_lib import Button, Slider, DropdownButton
from json import load

class ColourChooser(Frame):
    def __init__(self, _master, parent_button, initial = "#ffffff", customColours = [], *args, **kwargs):
        super().__init__(
            _master, 
            bg = "#ffffff", highlightbackground = "#cccccc", highlightcolor = "#cccccc", highlightthickness = 1, 
            width = 250, height = 350, 
            *args, **kwargs
        )

        self.parent_button = parent_button
        self.colour = StringVar(value = initial)

        self.main_colour_display = Label(self, bg = self.colour.get(), border = 1, relief = SOLID)
        self.main_colour_display.place(x = 4, y = 10, width = 240, height = 85)

        default_colours_label = Label(self, text = "Default colours", font = ("Arial", 12), anchor = W, bg = "#ffffff")
        default_colours_label.place(x = 4, y = 105, width = 100, height = 10)

        with open("preset_colours.json") as f:
            self.default_colours = load(f)

        i = 0
        j = 0
        for colour_key in self.default_colours.keys():
            standard_colour_display = Label(self, bg = self.default_colours[colour_key], border = 1, relief = SOLID)
            standard_colour_display.place(x = i * 24 + 6, y = j * 25 + 120, width = 20, height = 20)
            standard_colour_display.bind(
                "<Button>", 
                lambda event, default_colour = self.default_colours[colour_key]: self.update_colour_displays(colour = default_colour)
            )
            if i < 9:
                i += 1
            else:
                i = 0
                j += 1

        self.custom_colours_label = Label(self, text = "Custom colours", font = ("Arial", 12), anchor = W, bg = "#ffffff")
        self.custom_colours_label.place(x = 4, y = 175, width = 100, height = 10)

        self.custom_colour_displays = []
        self.custom_colour_displays_active_pointer = len(customColours)

        i = 0
        for customColour in customColours:
            self.custom_colour_displays.append(Label(self, bg = customColour, border = 1, relief = SOLID))
            self.custom_colour_displays[i].place(x = i * 24 + 6, y = 190, width = 20, height = 20)
            self.custom_colour_displays[i].bind("<Button>", self.update_custom_colour_displays)
            self.custom_colour_displays[i].active = True
            i += 1

        for j in range(i, 10):
            self.custom_colour_displays.append(Label(self, bg = "#ffffff", border = 1, relief = SOLID))
            self.custom_colour_displays[j].place(x = (j) * 24 + 6, y = 190, width = 20, height = 20)
            self.custom_colour_displays[j].bind("<Button>", self.update_custom_colour_displays)
            self.custom_colour_displays[j].active = False

        self.red_slider = Slider(self, label_name = "R", from_ = 0, to = 255, initial = 0)
        self.red_slider.place(x = 0, y = 230)
        self.red_slider.bind("<<ValueChange>>", lambda event: self.update_colour_from_sliders(event, 1))
        self.red_slider.entry.bind("<FocusOut>", self.parent_button.handleFocusOut)

        self.green_slider = Slider(self, label_name = "G", from_ = 0, to = 255, initial = 0)
        self.green_slider.place(x = 0, y = 255)
        self.green_slider.bind("<<ValueChange>>", lambda event: self.update_colour_from_sliders(event, 3))
        self.green_slider.entry.bind("<FocusOut>", self.parent_button.handleFocusOut)

        self.blue_slider = Slider(self, label_name = "B", from_ = 0, to = 255, initial = 0)
        self.blue_slider.place(x = 0, y = 280)
        self.blue_slider.bind("<<ValueChange>>", lambda event: self.update_colour_from_sliders(event, 5))
        self.blue_slider.entry.bind("<FocusOut>", self.parent_button.handleFocusOut)

        self.hexCode_entry_label = Label(self, text = "Hex: ", font = ("Arial", 12), bg = "#ffffff")
        self.hexCode_entry_label.place(x = 5, y = 315, width = 30, height = 25)

        self.colour.trace_add("write", self.validate_hexCode_inp)
        self.hexCode_entry = Entry(
            self, textvariable = self.colour, bg = "#ffffff", fg = "#000000", font = ("Arial", 15), 
            validate = "key", validatecommand = (self.register(self.validate_hexCode_input), "%P")
        )
        self.hexCode_entry.place(x = 40, y = 315, width = 80, height = 25)
        self.hexCode_entry.bind("<FocusOut>", self.parent_button.handleFocusOut)

        self.cancel_button = Button(
            self, text = "Cancel", font = ("Arial", 14), 
            command = lambda: self.parent_button.handleFocusOut(None)
        )
        self.cancel_button.place(x = 135, y = 315, width = 50, height = 25)

        self.Set_button = Button(self, text = "Set", font = ("Arial", 14), command = self.set_colour)
        self.Set_button.place(x = 190, y = 315, width = 50, height = 25)

        self.update_colour_displays(initial)

    def validate_hexCode_inp(self, *args):
        inp = self.colour.get()[1: ]
        if inp != "" and not(inp.isnumeric()):
            for item in inp:
                if not(item.isnumeric()) and item.lower() not in ("a", "b", "c", "d", "e", "f"):
                    self.colour.set("#" + inp.replace(item, ""))
                    self.hexCode_entry.icursor(self.hexCode_entry.index(INSERT) - 1)
                    return
        elif len(inp) > 6:
            self.colour.set("#" + inp[ :6])
        
        if len(inp) == 6:
            self.update_colour_displays()
    
    def validate_hexCode_input(self, newValue):
        if len(newValue) < 1: 
            return False
        else:
            return newValue[ :1] == "#"

    def get_colour_from_value(self, value: int):
        return f"{hex(value)[2: ]:>02}"
    
    def get_value_from_colour(self, colour: str):
        return int(colour, 16)

    def update_colour_from_sliders(self, event, colourPointer: int):
        colourHex = self.get_colour_from_value(event.widget.value.get())
        colour_hexCode = self.colour.get()
        self.colour.set(colour_hexCode[ :colourPointer] + colourHex + colour_hexCode[colourPointer + 2: ])
        self.update_colour_displays()

    def update_colour_displays(self, colour: str = None):
        if colour == None:
            self.main_colour_display.configure(bg = self.colour.get())
        else:
            self.colour.set(value = colour)
            self.main_colour_display.configure(bg = colour)
        
        colour_hexCode = self.colour.get()
        self.red_slider.value.set(value = self.get_value_from_colour(colour_hexCode[1:3]))
        self.red_slider.update_entry()
        self.green_slider.value.set(value = self.get_value_from_colour(colour_hexCode[3:5]))
        self.green_slider.update_entry()
        self.blue_slider.value.set(value = self.get_value_from_colour(colour_hexCode[5:7]))
        self.blue_slider.update_entry()

    def update_custom_colour_displays(self, event):
        if event.widget.active:
            self.update_colour_displays(colour = event.widget["bg"])
    
    def get_custom_colours(self):
        custom_colours = []
        for i in range(0, self.custom_colour_displays_active_pointer):
            custom_colours.append(self.custom_colour_displays[i]["bg"])

        return custom_colours

    def set_colour(self):
        self.parent_button.handleFocusOut(None)

        for i in range(self.custom_colour_displays_active_pointer - 1, -1, -1):
            self.custom_colour_displays[i + 1].configure(bg = self.custom_colour_displays[i]["bg"])

        if self.custom_colour_displays_active_pointer < 9:
            self.custom_colour_displays[self.custom_colour_displays_active_pointer].active = True
            self.custom_colour_displays_active_pointer += 1
        
        copyFound = False
        for i in range(1, self.custom_colour_displays_active_pointer):
            if copyFound:
                self.custom_colour_displays[i - 1].configure(bg = self.custom_colour_displays[i]["bg"])
            elif self.custom_colour_displays[i]["bg"] == self.colour.get():
                copyFound = True
        if copyFound:
            self.custom_colour_displays[self.custom_colour_displays_active_pointer - 1].configure(
                bg = self.custom_colour_displays[self.custom_colour_displays_active_pointer]["bg"]
            )
            self.custom_colour_displays_active_pointer -= 1
            self.custom_colour_displays[self.custom_colour_displays_active_pointer].active = False
            self.custom_colour_displays[self.custom_colour_displays_active_pointer].configure(bg = "#ffffff")
            
        self.custom_colour_displays[0].configure(bg = self.colour.get())

        self.event_generate("<<ColourSet>>")


if __name__ == "__main__":
    def update_text_colour(event):
        print(event.widget.colour.get())

    root = Tk()

    root.geometry("400x600")

    textColour_button = DropdownButton(root, text = "Set Colour", font = ("Arial", 18))
    textColour_button.place(x = 5, y = 5, width = 100, height = 30)
    textColourChooser = ColourChooser(root, textColour_button)
    textColourChooser.bind("<<ColourSet>>", update_text_colour)
    textColour_button.configure_dropdown(textColourChooser)

    root.mainloop()