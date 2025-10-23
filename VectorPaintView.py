from tkinter import *
from tkinter import font, filedialog
from ColourPicker import DropdownButton, ColourChooser
from VPTK_lib import Button, Slider, DropdownButton, ScrollableFrame
from json import load, dump

class MenuBar(Frame):
    def __init__(self, _master: Tk):
        super().__init__(_master, bg = "#aaaaaa", width = 1000, height = 30)

        self.file_button = DropdownButton(self, text = "File", font = ("Arial", 16))
        self.file_button.place(x = 5, y = 5, width = 40, height = 20)
        self.file_dropDown = Frame(
            self.master, 
            bg = "#ffffff", highlightbackground = "#cccccc", highlightcolor = "#cccccc", highlightthickness = 1, 
            width = 102, height = 122
        )
        self.file_button.configure_dropdown(self.file_dropDown)

        self.open_file_button = Button(
            self.file_dropDown, text = "Open", anchor = NW, font = ("Arial", 13), 
            command = self.master.open_file
        )
        self.open_file_button.place(x = 5, y = 5, width = 90, height = 20) 

        self.close_file_button = Button(
            self.file_dropDown, text = "Close", anchor = NW, font = ("Arial", 13), 
            command = self.master.close_file
        )
        self.close_file_button.place(x = 5, y = 25, width = 90, height = 20)


        self.new_file_button = Button(
            self.file_dropDown, text = "New File", anchor = NW, font = ("Arial", 13), 
            command = self.master.start_create_new_file
        )
        self.new_file_button.place(x = 5, y = 50, width = 90, height = 20)


        self.save_file_button = Button(
            self.file_dropDown, text = "Save", anchor = NW, font = ("Arial", 13), 
            command = self.master.save_file
        )
        self.save_file_button.place(x = 5, y = 75, width = 90, height = 20)

        if self.master.sessionData["autosave"]:
            autosave_text = "Auto Save ✓"
        else:
            autosave_text = "Auto Save ✗"

        self.autosave_file_button = Button(
            self.file_dropDown, text = autosave_text, anchor = NW, font = ("Arial", 13), 
            command = self.master.toggle_autosave
        )
        self.autosave_file_button.place(x = 5, y = 95, width = 90, height = 20)


        seperator = Label(self, bg = "#cccccc")
        seperator.place(x = 50, y = 2, width = 2, height = 26)


        self.mode_quickDisplay = Label(self, text = self.get_mode_symbol(), highlightcolor = "#cccccc", highlightthickness = 1)
        self.mode_button = DropdownButton(self, text = "Mode", font = ("Arial", 16))
        self.modeChooser = Frame(
            self.master, 
            bg = "#ffffff", highlightbackground = "#cccccc", highlightcolor = "#cccccc", highlightthickness = 1, 
            width = 237, height = 80
        )
        self.mode_button.configure_dropdown(self.modeChooser)


        self.mode_display = Label(
            self.modeChooser, text = f"Current mode: {self.master.sessionData['mode']}", 
            fg = "#000000", bg = "#ffffff", font = ("Arial", 16)
        )
        self.mode_display.place(x = 119, y = 8, height = 20, anchor = N)

        self.line_mode = Button(
            self.modeChooser, text = "✎", font = ("Helevetica", 20), 
            command = lambda: self.set_mode("line")
        )
        self.line_mode.place(x = 5, y = 40, width = 35, height = 25)

        self.rectangle_mode = Button(
            self.modeChooser, text = "▭", font = ("Helevetica", 20), 
            command = lambda: self.set_mode("rectangle")
        )
        self.rectangle_mode.place(x = 43, y = 40, width = 35, height = 25)

        self.oval_mode = Button(
            self.modeChooser, text = "⬭", anchor = S, font = ("Helevetica", 20), 
            command = lambda: self.set_mode("oval")
        )
        self.oval_mode.place(x = 81, y = 40, width = 35, height = 25)

        self.del_mode = Button(
            self.modeChooser, text = "T", font = ("Helevetica", 20), 
            command = lambda: self.set_mode("text")
        )
        self.del_mode.place(x = 119, y = 40, width = 35, height = 25)

        self.del_mode = Button(
            self.modeChooser, text = "⌫", font = ("Helevetica", 20), 
            command = lambda: self.set_mode("eraser")
        )
        self.del_mode.place(x = 157, y = 40, width = 35, height = 25)

        self.cursor_mode = Button(
            self.modeChooser, text = "🐁", font = ("Helevetica", 20), 
            command = lambda: self.set_mode("cursor")
        )
        self.cursor_mode.place(x = 195, y = 40, width = 35, height = 25)


        self.fill_colour_quickDisplay = Label(
            self, bg = self.master.sessionData["currFillColour"], 
            highlightcolor = "#cccccc", highlightthickness = 1
        )
        self.fill_colour_button = DropdownButton(self, text = "Fill", font = ("Arial", 16))
        self.fill_colourChooser = ColourChooser(
            self.master, self.fill_colour_button, 
            initial = self.master.sessionData["currFillColour"], customColours = self.master.sessionData["customFillColours"]
            )
        self.fill_colourChooser.bind("<<ColourSet>>", self.set_fillcolour)
        self.fill_colour_button.configure_dropdown(self.fill_colourChooser)


        self.outline_colour_quickDisplay = Label(
            self, bg = self.master.sessionData["currOutlineColour"], 
            highlightcolor = "#cccccc", highlightthickness = 1
        )
        self.outline_colour_button = DropdownButton(self, text = "Outline", font = ("Arial", 16))
        self.outline_colourChooser = ColourChooser(
            self.master, self.outline_colour_button, 
            initial = self.master.sessionData["currOutlineColour"], customColours = self.master.sessionData["customOutlineColours"]
            )
        self.outline_colourChooser.bind("<<ColourSet>>", self.set_outlinecolour)
        self.outline_colour_button.configure_dropdown(self.outline_colourChooser)


        self.text_colour_quickDisplay = Label(
            self, bg = self.master.sessionData["currTextColour"], 
            highlightcolor = "#cccccc", highlightthickness = 1
        )
        self.text_colour_button = DropdownButton(self, text = "Fg", font = ("Arial", 16))
        self.text_colourChooser = ColourChooser(
            self.master, self.text_colour_button, 
            initial = self.master.sessionData["currTextColour"], customColours = self.master.sessionData["customTextColours"]
            )
        self.text_colourChooser.bind("<<ColourSet>>", self.set_textcolour)
        self.text_colour_button.configure_dropdown(self.text_colourChooser)


        self.thickness_button = DropdownButton(self, text = "Thickness", font = ("Arial", 16))
        self.thicknessChooser = Frame(
            self.master, 
            bg = "#ffffff", highlightbackground = "#cccccc", highlightcolor = "#cccccc", highlightthickness = 1, 
            width = 258, height = 115
        )
        self.thickness_button.configure_dropdown(self.thicknessChooser)

        self.thickness_display = Label(
            self.thicknessChooser, text = "Set Thickness:", 
            fg = "#000000", bg = "#ffffff", font = ("Arial", 16)
        )
        self.thickness_display.place(x = 125, y = 8, height = 20, anchor = N)

        self.no_thickness_button = Button(
            self.thicknessChooser, text = "None", font = ("Helevetica", 13), 
            command = lambda: self.set_thickness_slider_val(0)
        )
        self.no_thickness_button.place(x = 18, y = 40, width = 52, height = 25)

        self.thin_thickness_button = Button(
            self.thicknessChooser, text = "Thin", font = ("Helevetica", 13), 
            command = lambda: self.set_thickness_slider_val(2)
        )
        self.thin_thickness_button.place(x = 75, y = 40, width = 52, height = 25)

        self.medium_thickness_button = Button(
            self.thicknessChooser, text = "Medium", font = ("Helevetica", 13), 
            command = lambda: self.set_thickness_slider_val(8)
        )
        self.medium_thickness_button.place(x = 132, y = 40, width = 52, height = 25)

        self.thick_thickness_button = Button(
            self.thicknessChooser, text = "Thick", font = ("Helevetica", 13), 
            command = lambda: self.set_thickness_slider_val(25)
        )
        self.thick_thickness_button.place(x = 189, y = 40, width = 52, height = 25)

        self.thickness_slider = Slider(
            self.thicknessChooser, label_name = "", from_ = 1, to = 100, 
            initial = self.master.sessionData["currThickness"]
        )
        self.thickness_slider.place(x = 0, y = 80)
        self.thickness_slider.bind("<<ValueChange>>", lambda event: self.set_thickness())
        self.thickness_slider.entry.bind("<FocusOut>", self.thickness_button.handleFocusOut)


        self.fontlist = font.families()
        self.currFontFamily = StringVar(value = self.master.sessionData["currFontFamily"])
        self.fontFamily_chooser = OptionMenu(self, self.currFontFamily, *self.fontlist, command = self.set_fontFamily)


        self.fontsize_button = DropdownButton(self, text = "Fontsize", font = ("Arial", 16))
        self.fontsizeChooser = Frame(
            self.master, 
            bg = "#ffffff", highlightbackground = "#cccccc", highlightcolor = "#cccccc", highlightthickness = 1, 
            width = 258, height = 115
        )
        self.fontsize_button.configure_dropdown(self.fontsizeChooser)

        self.fontsize_display = Label(
            self.fontsizeChooser, text = "Set Fontsize:", 
            fg = "#000000", bg = "#ffffff", font = ("Arial", 16)
        )
        self.fontsize_display.place(x = 125, y = 8, height = 20, anchor = N)

        self.small_font_button = Button(
            self.fontsizeChooser, text = "Small", font = ("Helevetica", 16), 
            command = lambda: self.set_fontsize_slider_val(8)
        )
        self.small_font_button.place(x = 18, y = 40, width = 52, height = 25)

        self.medium_font_button = Button(
            self.fontsizeChooser, text = "Medium", font = ("Helevetica", 13), 
            command = lambda: self.set_fontsize_slider_val(16)
        )
        self.medium_font_button.place(x = 75, y = 40, width = 52, height = 25)

        self.large_font_button = Button(
            self.fontsizeChooser, text = "Large", font = ("Helevetica", 13), 
            command = lambda: self.set_fontsize_slider_val(32)
        )
        self.large_font_button.place(x = 132, y = 40, width = 52, height = 25)

        self.big_font_button = Button(
            self.fontsizeChooser, text = "BIG", font = ("Impact", 20), 
            command = lambda: self.set_fontsize_slider_val(64)
        )
        self.big_font_button.place(x = 189, y = 40, width = 52, height = 25)

        self.fontsize_slider = Slider(
            self.fontsizeChooser, label_name = "", from_ = 1, to = 120, 
            initial = self.master.sessionData["currFontsize"]
        )
        self.fontsize_slider.place(x = 0, y = 80)
        self.fontsize_slider.bind("<<ValueChange>>", lambda event: self.set_fontsize())
        self.fontsize_slider.entry.bind("<FocusOut>", self.fontsize_button.handleFocusOut)   


        seperator = Label(self, bg = "#cccccc")
        seperator.place(x = 816, y = 2, width = 2, height = 26)


        self.undo_button = Button(
            self, text = "⟲", font = ("Helevetica", 20, "bold"), 
            command = self.undo
        )
        self.undo_button.place(x = 823, y = 5, width = 20, height = 20)

        self.redo_button = Button(
            self, text = "⟳", font = ("Helevetica", 20, "bold"), 
            command = self.redo
        )
        self.redo_button.place(x = 843, y = 5, width = 20, height = 20)


        seperator = Label(self, bg = "#cccccc")
        seperator.place(x = 868, y = 2, width = 2, height = 26)


        self.zoom_display = Label(
            self, text = f"Zoom: {int(self.master.sessionData['canvasScaleFactor'] * 100)}%", 
            fg = "#000000", bg = "#cccccc", font = ("Arial", 16)
            )
        self.zoom_display.place(x = 875, y = 5, width = 100, height = 20)

        self.plus_zoom_button = Button(
            self, text = "+", font = ("Arial", 12, "bold"), compound = CENTER, 
            command = lambda: self.master.scale_canvas(2)
        )
        self.plus_zoom_button.place(x = 975, y = 5, width = 16, height = 10)

        self.minus_zoom_button = Button(
            self, text = "-", font = ("Arial", 12, "bold"), compound = CENTER, 
            command = lambda: self.master.scale_canvas(0.5)
        )
        self.minus_zoom_button.place(x = 975, y = 15, width = 16, height = 10)

        self.config_menu_elements()
    
    def place_mode_menu(self):
        self.mode_quickDisplay.place(x = 57, y = 5, width = 20, height = 20)
        self.mode_button.place(x = 77, y = 5, width = 60, height = 20)
    
    def place_fillColour_menu(self, x):
        self.fill_colour_quickDisplay.place(x = x, y = 5, width = 20, height = 20)
        self.fill_colour_button.place(x = x + 20, y = 5, width = 60, height = 20)

    def place_outlineColour_menu(self, x):
        self.outline_colour_quickDisplay.place(x = x, y = 5, width = 20, height = 20)
        self.outline_colour_button.place(x = x + 20, y = 5, width = 60, height = 20)
    
    def place_textColour_menu(self, x):
        self.text_colour_quickDisplay.place(x = x, y = 5, width = 20, height = 20)
        self.text_colour_button.place(x = x + 20, y = 5, width = 60, height = 20)

    def place_fontFamily_menu(self, x):
        self.fontFamily_chooser.place(x = x, y = 5, width = 230, height = 20)
    
    def place_thickness_menu(self, x):
        self.thickness_button.place(x = x, y = 5, width = 80, height = 20)

    def place_fontsize_menu(self, x):
        self.fontsize_button.place(x = x, y = 5, width = 80, height = 20)

    def place_forget_all_menu_elements(self):
        self.mode_quickDisplay.place_forget()
        self.mode_button.place_forget()

        self.fill_colour_quickDisplay.place_forget()
        self.fill_colour_button.place_forget()

        self.outline_colour_quickDisplay.place_forget()
        self.outline_colour_button.place_forget()

        self.fontFamily_chooser.place_forget()

        self.text_colour_quickDisplay.place_forget()
        self.text_colour_button.place_forget()

        self.thickness_button.place_forget()

        self.fontsize_button.place_forget()


    def set_mode(self, mode):
        self.mode_display.configure(text = f"Current mode: {mode}")
        self.master.sessionData["mode"] = mode
        self.mode_quickDisplay.configure(text = self.get_mode_symbol())

        self.config_menu_elements()

        if self.master.textEntry.winfo_ismapped():
            self.master.close_textEntry(None)

        self.master.update_sessionData()
    
    def config_menu_elements(self):
        self.place_forget_all_menu_elements()

        if self.master.sessionData["currOpenfile"] != None:
            match self.master.sessionData["mode"]:
                case "line":
                    self.place_mode_menu()
                    self.place_fillColour_menu(142)
                    self.place_thickness_menu(227)
                case "text":
                    self.place_mode_menu()
                    self.place_fontFamily_menu(142)
                    self.place_textColour_menu(377)
                    self.place_fontsize_menu(462)
                case mode if mode in ["rectangle", "oval"]:
                    self.place_mode_menu()
                    self.place_fillColour_menu(142)
                    self.place_outlineColour_menu(227)
                    self.place_thickness_menu(312)
                case mode if mode in ["eraser", "cursor"]:
                    self.place_mode_menu()
    
    def get_mode_symbol(self):
        match self.master.sessionData["mode"]:
            case "line":
                return "✎"
            case "rectangle":
                return "▭"
            case "oval":
                return "⬭"
            case "text":
                return "T"
            case "eraser":
                return "⌫"
            case "cursor":
                return "🐁"
    
    def set_thickness(self):
        self.master.sessionData["currThickness"] = int(self.thickness_slider.entry.get())
        self.master.update_sessionData()
    
    def set_thickness_slider_val(self, value):
        self.thickness_slider.value.set(value = value)
        self.thickness_slider.handle_slider_change()
    
    def set_fontsize(self):
        self.master.sessionData["currFontsize"] = int(self.fontsize_slider.entry.get())
        self.master.update_sessionData()
    
    def set_fontsize_slider_val(self, value):
        self.fontsize_slider.value.set(value = value)
        self.fontsize_slider.handle_slider_change()
    
    def set_fillcolour(self, event):
        colour = event.widget.colour.get()
        self.master.sessionData["currFillColour"] = colour

        self.master.sessionData["customFillColours"] = self.fill_colourChooser.get_custom_colours()

        self.fill_colour_quickDisplay.configure(bg = colour)

        self.master.update_sessionData()
    
    def set_outlinecolour(self, event):
        colour = event.widget.colour.get()
        self.master.sessionData["currOutlineColour"] = colour

        self.master.sessionData["customOutlineColours"] = self.outline_colourChooser.get_custom_colours()

        self.outline_colour_quickDisplay.configure(bg = colour)

        self.master.update_sessionData()
    
    def set_textcolour(self, event):
        colour = event.widget.colour.get()
        self.master.sessionData["currTextColour"] = colour

        self.master.sessionData["customTextColours"] = self.text_colourChooser.get_custom_colours()

        self.text_colour_quickDisplay.configure(bg = colour)

        self.master.update_sessionData()

    def set_fontFamily(self, fontFamily):
        self.master.sessionData["currFontFamily"] = fontFamily
        self.master.update_sessionData()

    def undo(self):
        if self.master.sessionData["currOpenfile"] != None:
            self.master.textEntry.place_forget()
            self.master.controller.undo()
    
    def redo(self):
        if self.master.sessionData["currOpenfile"] != None:
            self.master.controller.redo()


class PrecisionMenu(Frame):
    def __init__(self, master, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.selected_item = None

        self.elementName_label = Label(
            self, text = "", font = ("Airal", 18), anchor = NW, 
            fg = "#000000", bg = "#ffffff"
        )
        self.elementName_label.place(x = 5, y = 5, width = 240, height = 30)

        self.dataType_label = Label(
            self, text = "", font = ("Airal", 15), anchor = NW, 
            fg = "#000000", bg = "#ffffff"
        )

        self.x1_label = Label(self, text = "x1", font = ("Airal", 15), fg = "#000000", bg = "#ffffff")
        self.x1_entry = Entry(self, font = ("Airal", 15))
        self.x1_entry.bind("<Return>", self.set_x1)

        self.y1_label = Label(self, text = "y1", font = ("Airal", 15), fg = "#000000", bg = "#ffffff")
        self.y1_entry = Entry(self, font = ("Airal", 15))
        self.y1_entry.bind("<Return>", self.set_y1)

        self.x2_label = Label(self, text = "x2", font = ("Airal", 15), fg = "#000000", bg = "#ffffff")
        self.x2_entry = Entry(self, font = ("Airal", 15))
        self.x2_entry.bind("<Return>", self.set_x2)

        self.y2_label = Label(self, text = "y2", font = ("Airal", 15), fg = "#000000", bg = "#ffffff")
        self.y2_entry = Entry(self, font = ("Airal", 15))
        self.y2_entry.bind("<Return>", self.set_y2)

        self.thickness_label = Label(
            self, text = "Thickness", font = ("Airal", 15), anchor = NW, 
            fg = "#000000", bg = "#ffffff"
        )
        self.thickness_entry = Entry(self, font = ("Airal", 15))
        self.thickness_entry.bind("<Return>", self.set_thickness)

        self.fillColour_label = Label(self, text = "Fill Colour", font = ("Airal", 15), anchor = NW,
            fg = "#000000", bg = "#ffffff"
        )
        self.fillColour_entry = Entry(self, font = ("Airal", 15))
        self.fillColour_entry.bind("<Return>", self.set_fillColour)

        self.outlineColour_label = Label(self, text = "Outline Colour", font = ("Airal", 15), anchor = NW,
            fg = "#000000", bg = "#ffffff"
        )
        self.outlineColour_entry = Entry(self, font = ("Airal", 15))
        self.outlineColour_entry.bind("<Return>", self.set_outlineColour)

        self.fontsize_label = Label(self, text = "Font Size", font = ("Airal", 15), anchor = NW,
            fg = "#000000", bg = "#ffffff"
        )
        self.fontsize_entry = Entry(self, font = ("Airal", 15))
        self.fontsize_entry.bind("<Return>", self.set_fontsize)

        self.fontFamily_label = Label(self, text = "Font Family", font = ("Airal", 15), anchor = NW,
            fg = "#000000", bg = "#ffffff"
        )
        self.fontFamily_entry = Entry(self, font = ("Airal", 15))
        self.fontFamily_entry.bind("<Return>", self.set_fontFamily)

        self.textColour_label = Label(self, text = "Text Colour", font = ("Airal", 15), anchor = NW,
            fg = "#000000", bg = "#ffffff"
        )
        self.textColour_entry = Entry(self, font = ("Airal", 15))
        self.textColour_entry.bind("<Return>", self.set_textColour)
    
    def place_dataType(self):
        self.dataType_label.place(x = 5, y = 50, width = 240, height = 25)
        
    def place_xy1(self, y, x1, y1):
        self.x1_label.place(x = 5, y = y, width = 20, height = 25)
        self.x1_entry.place(x = 25, y = y, width = 90, height = 25)
        self.x1_entry.delete(0, END)
        self.x1_entry.insert(0, x1)

        self.y1_label.place(x = 130, y = y, width = 20, height = 25)
        self.y1_entry.place(x = 150, y = y, width = 90, height = 25)
        self.y1_entry.delete(0, END)
        self.y1_entry.insert(0, y1)
    
    def place_xy2(self, y, x2, y2):
        self.x2_label.place(x = 5, y = y, width = 20, height = 25)
        self.x2_entry.place(x = 25, y = y, width = 90, height = 25)
        self.x2_entry.delete(0, END)
        self.x2_entry.insert(0, x2)

        self.y2_label.place(x = 130, y = y, width = 20, height = 25)
        self.y2_entry.place(x = 150, y = y, width = 90, height = 25)
        self.y2_entry.delete(0, END)
        self.y2_entry.insert(0, y2)
    
    def place_thickness(self, y, thickness):
        self.thickness_label.place(x = 5, y = y, width = 120, height = 25)
        self.thickness_entry.place(x = 150, y = y, width = 90, height = 25)
        self.thickness_entry.delete(0, END)
        self.thickness_entry.insert(0, thickness)
    
    def place_fillColour(self, y, fillColour):
        self.fillColour_label.place(x = 5, y = y, width = 120, height = 25)
        self.fillColour_entry.place(x = 150, y = y, width = 90, height = 25)
        self.fillColour_entry.delete(0, END)
        self.fillColour_entry.insert(0, fillColour)
    
    def place_outlineColour(self, y, outlineColour):
        self.outlineColour_label.place(x = 5, y = y, width = 120, height = 25)
        self.outlineColour_entry.place(x = 150, y = y, width = 90, height = 25)
        self.outlineColour_entry.delete(0, END)
        self.outlineColour_entry.insert(0, outlineColour)
    
    def place_fontsize(self, y, fontsize):
        self.fontsize_label.place(x = 5, y = y, width = 120, height = 25)
        self.fontsize_entry.place(x = 150, y = y, width = 90, height = 25)
        self.fontsize_entry.delete(0, END)
        self.fontsize_entry.insert(0, fontsize)
    
    def place_fontFamily(self, y, fontFamily):
        self.fontFamily_label.place(x = 5, y = y, width = 120, height = 25)
        self.fontFamily_entry.place(x = 150, y = y, width = 90, height = 25)
        self.fontFamily_entry.delete(0, END)
        self.fontFamily_entry.insert(0, fontFamily)
    
    def place_textColour(self, y, textColour):
        self.textColour_label.place(x = 5, y = y, width = 120, height = 25)
        self.textColour_entry.place(x = 150, y = y, width = 90, height = 25)
        self.textColour_entry.delete(0, END)
        self.textColour_entry.insert(0, textColour)
    
    def place_forget_all_elements(self):
        self.dataType_label.place_forget()

        self.x1_label.place_forget()
        self.x1_entry.place_forget()
        self.y1_label.place_forget()
        self.y1_entry.place_forget()

        self.x2_label.place_forget()
        self.x2_entry.place_forget()
        self.y2_label.place_forget()
        self.y2_entry.place_forget()

        self.thickness_label.place_forget()
        self.thickness_entry.place_forget()
        self.fillColour_label.place_forget()
        self.fillColour_entry.place_forget()
        self.outlineColour_label.place_forget()
        self.outlineColour_entry.place_forget()

        self.fontsize_label.place_forget()
        self.fontsize_entry.place_forget()
        self.fontFamily_label.place_forget()
        self.fontFamily_entry.place_forget()
        self.textColour_label.place_forget()
        self.textColour_entry.place_forget()
    
    def set_x1(self, event):
        """
        item_coords = self.master.canvas.coords(self.selected_item)
        x1 = int(event.widget.get())
        y1, x2, y2 = item_coords[1], item_coords[2], item_coords[3]
        self.master.canvas.coords(self.selected_item, x1, y1, x2, y2)

        self.master.
        """
        pass

    def set_y1(self, event):
        pass

    def set_x2(self, event):
        pass

    def set_y2(self, event):
        pass

    def set_thickness(self, event):
        pass

    def set_fillColour(self, event):
        pass

    def set_outlineColour(self, event):
        pass

    def set_fontsize(self, event):
        pass

    def set_fontFamily(self, event):
        pass

    def set_textColour(self, event):
        pass

    def config_elements(self, selected_item = None):
        self.selected_item = selected_item
        self.place_forget_all_elements()

        if selected_item != None:
            self.elementName_label.configure(text = f"Item ID: {selected_item}")
            self.place_dataType()

            item_coords = self.master.canvas.coords(selected_item)
            sf = self.master.sessionData["canvasScaleFactor"]
            self.place_xy1(100, item_coords[0] * sf, item_coords[1] * sf)   

            match self.master.canvas.type(selected_item):
                case "line":
                    self.dataType_label.configure(text = "DataType: Line")
                    self.place_xy2(130, item_coords[2] * sf, item_coords[3] * sf)
                    config = self.master.canvas.itemconfig(selected_item)
                    self.place_thickness(180, config["width"][-1])
                    self.place_fillColour(230, config["fill"][-1])
                case "text":
                    self.dataType_label.configure(text = "DataType: Text")
                    config = self.master.canvas.itemconfig(selected_item)
                    item_font_name = self.master.canvas.itemcget(selected_item, "font")
                    last_space_index = item_font_name.rfind(" ")
                    self.place_fontsize(150, int(int(item_font_name[last_space_index + 1:]) // self.master.sessionData["canvasScaleFactor"]))
                    self.place_fontFamily(
                        180, item_font_name[:last_space_index].replace("{", "").replace("}", "")
                    )
                    self.place_textColour(210, config["fill"][-1])
                case "rectangle":
                    self.dataType_label.configure(text = "DataType: Rectangle")
                    self.place_xy2(130, item_coords[2], item_coords[3])
                    config = self.master.canvas.itemconfig(selected_item)
                    self.place_thickness(180, config["width"][-1]) 
                    self.place_fillColour(230, config["fill"][-1])
                    self.place_outlineColour(260, config["outline"][-1])
                case "oval":
                    self.dataType_label.configure(text = "DataType: Oval")
                    self.place_xy2(130, item_coords[2], item_coords[3])
                    config = self.master.canvas.itemconfig(selected_item)
                    self.place_thickness(180, config["width"][-1]) 
                    self.place_fillColour(230, config["fill"][-1])
                    self.place_outlineColour(260, config["outline"][-1])           
        else:
            self.elementName_label.configure(text = "No Item Selected")


class VectorPaintView(Tk):
    def __init__(self, controller, model):
        super().__init__()

        self.model = model

        self.geometry("1000x700")

        self.controller = controller

        self.currObject = None

        with open("sessionData.json") as f:
            self.sessionData = load(f)

        self.controller.set_save_status(self.sessionData["autosave"])

        self.canvasContainer = ScrollableFrame(self, width = 1000, height = 670, bg = "#2f2f2f")
        self.canvasContainer.place(x = 0, y = 30, width = 1000, height = 670)


        self.menuBar = MenuBar(self)
        self.menuBar.place(x = 0, y = 0)

        self.precision_mode_terminal = PrecisionMenu(
            self, bg = "#ffffff", 
            highlightbackground = "#cccccc", highlightcolor = "#cccccc", highlightthickness = 1
        )

        self.textEntry = Entry(self)
        self.currSelected_text = None

        currFilepath = self.sessionData["currOpenfile"]
        if currFilepath != None:
            self.open_file(filepath = currFilepath)
        
            model.subscribe(self)
        else:
            self.title("VectorPaintView")
    

    def start_draw(self, event):
        mode = self.sessionData["mode"]

        if mode == "eraser":
            self.delete_item(event)
        elif mode != "cursor":
            self.pivot = event.x, event.y

            currFillColour = self.sessionData["currFillColour"]
            currOutlineColour = self.sessionData["currOutlineColour"]
            currThickness = self.sessionData["currThickness"]

            sf = self.sessionData["canvasScaleFactor"]

            match mode:
                case "line":
                    self.currObject = self.canvas.create_line(
                        event.x, event.y, event.x, event.y, 
                        fill = currFillColour, width = currThickness * sf
                    )
                case "rectangle":
                    self.currObject = self.canvas.create_rectangle(
                        event.x, event.y, event.x, event.y, 
                        fill = currFillColour, outline = currOutlineColour, width = currThickness * sf
                    )
                case "oval":
                    self.currObject = self.canvas.create_oval(
                        event.x, event.y, event.x, event.y, 
                        fill = currFillColour, outline = currOutlineColour, width = currThickness * sf
                    )
                case "text":
                    initial_text = "< Double Click To Edit >"
                    self.currObject = self.canvas.create_text(
                        event.x, event.y, 
                        text = initial_text, font = (self.sessionData["currFontFamily"], int(self.sessionData["currFontsize"] * sf)), 
                        fill = self.sessionData["currTextColour"]
                    )
                    self.canvas.tag_bind(
                        self.currObject, "<Double-Button-1>", 
                        lambda event, item = self.currObject: self.open_textEntry(item)
                    )
        
    def continue_draw(self, event):
        mode = self.sessionData["mode"]

        if mode == "eraser":
            self.delete_item(event)
        elif mode != "cursor":
            coords_list = self.canvas.coords(self.currObject)

            match mode:
                case "line":
                    coords_list[2] = event.x
                    coords_list[3] = event.y
                case "text":
                    coords_list[0] = event.x
                    coords_list[1] = event.y
                case _:
                    if event.x < self.pivot[0]:
                        coords_list[0] = event.x
                    elif event.x > self.pivot[0]:
                        coords_list[2] = event.x
                    else:
                        coords_list[0], coords_list[2] = event.x, event.x

                    if event.y < self.pivot[1]:
                        coords_list[1] = event.y
                    elif event.y > self.pivot[1]:
                        coords_list[3] = event.y
                    else:
                        coords_list[1], coords_list[3] = event.y, event.y

            self.canvas.coords(self.currObject, coords_list)

    def stop_draw(self, event):
        mode = self.sessionData["mode"]

        if mode == "eraser":
            self.delete_item(event)
        elif mode != "cursor":
            self.continue_draw(event)

            sf = self.sessionData["canvasScaleFactor"]
            item_coords = [coord // sf for coord in self.canvas.coords(self.currObject)]

            item_data = {
                "dataType": mode, 
                "coords": item_coords
            }

            if mode == "text":
                item_data["fontFamily"] = self.sessionData["currFontFamily"]
                item_data["fontsize"] = self.sessionData["currFontsize"]
                item_data["text"] = self.canvas.itemcget(self.currObject, "text")
                item_data["textColour"] = self.sessionData["currTextColour"]
            else:
                item_data["fillColour"] = self.sessionData["currFillColour"]
                item_data["outlineColour"] = self.sessionData["currOutlineColour"]
                item_data["outlineThickness"] = self.sessionData["currThickness"]

            self.controller.create_item(self.currObject, item_data)
            
            self.currObject = None
            self.pivot = None

    def delete_item(self, event):
        overlapping_items = self.canvas.find_overlapping(event.x, event.y, event.x, event.y)

        if overlapping_items:
            self.delete_viewItem(overlapping_items[0])
            self.controller.delete_item(overlapping_items[0])

    
    def create_viewItem(self, item_data):
        match item_data["dataType"]:
            case "line":
                self.currObject = self.canvas.create_line(
                    item_data["coords"][0], item_data["coords"][1], item_data["coords"][2], item_data["coords"][3], 
                    fill = item_data["fillColour"], width = item_data["outlineThickness"]
                )
            case "rectangle":
                self.currObject = self.canvas.create_rectangle(
                    item_data["coords"][0], item_data["coords"][1], item_data["coords"][2], item_data["coords"][3], 
                    fill = item_data["fillColour"], outline = item_data["outlineColour"], width = item_data["outlineThickness"]
                )
            case "oval":
                self.currObject = self.canvas.create_oval(
                    item_data["coords"][0], item_data["coords"][1], item_data["coords"][2], item_data["coords"][3], 
                    fill = item_data["fillColour"], outline = item_data["outlineColour"], width = item_data["outlineThickness"]
                )
            case "text":
                self.currObject = self.canvas.create_text(
                    item_data["coords"][0], item_data["coords"][1], text = item_data["text"], 
                    font = (item_data["fontFamily"], item_data["fontsize"]), 
                    fill = item_data["textColour"]
                )
                self.canvas.tag_bind(
                    self.currObject, "<Double-Button-1>", 
                    lambda event, item = self.currObject: self.open_textEntry(item)
                )
    
    def delete_viewItem(self, item):
        self.canvas.delete(item)

    def config_text(self, item_tagid, new_text):
        self.canvas.itemconfigure(item_tagid, text = new_text)


    def open_textEntry(self, item):
        self.currSelected_text = item

        self.textEntry.delete(0, END)
        self.textEntry.insert(0, self.canvas.itemcget(item, "text"))

        self.textEntry.place(x = 2, y = 643, height = 30, width = 350)
        self.textEntry.bind("<Return>", self.close_textEntry)
        self.textEntry.bind("<KeyRelease>", self.on_textEntry_key)
    
    def on_textEntry_key(self, event):
        self.canvas.itemconfigure(self.currSelected_text, text = self.textEntry.get())
    
    def close_textEntry(self, event):
        self.textEntry.place_forget()
        self.textEntry.unbind("<Return>")
        self.textEntry.unbind("<KeyRelease>")

        currText = self.textEntry.get()

        if currText == "":
            self.delete_viewItem(self.currSelected_text)
            self.controller.delete_item(self.currSelected_text)
        else:
            self.controller.reconfig_text(self.currSelected_text, currText)

        self.currSelected_text = None


    def toggle_precision_mode(self, event):
        if self.precision_mode_terminal.winfo_ismapped():
            self.close_precision_mode()
        else:
            item_ids_under_pointer = self.canvas.find_withtag(CURRENT)
            if len(item_ids_under_pointer) > 0:
                clicked_item_id = item_ids_under_pointer[0]
                self.controller.get_item_data(clicked_item_id)
            self.open_precision_mode(event)
        
    def open_precision_mode(self, event):
        self.canvasContainer.place_configure(width = 750)
        self.canvasContainer.resize(750, 670)
        self.precision_mode_terminal.place(x = 750, y = 30, width = 250, height = 670)

        overlapping_item_ids = self.canvas.find_overlapping(event.x, event.y, event.x, event.y)
        if len(overlapping_item_ids) > 0:
            self.precision_mode_terminal.config_elements(overlapping_item_ids[-1])
        else:
            self.precision_mode_terminal.config_elements()

    def close_precision_mode(self):
        self.canvasContainer.place_configure(width = 1000)
        self.canvasContainer.resize(1000, 670)
        self.precision_mode_terminal.place_forget()


    def scale_canvas(self, sf, init = False):
        if self.sessionData["currOpenfile"] != None:
            old_sf = self.sessionData["canvasScaleFactor"]

            if init:
                true_sf = sf
            else:
                true_sf = old_sf * sf

            self.sessionData["canvasScaleFactor"] = true_sf

            #canvas applies sf to old sf
            self.canvas.scale(ALL, 0, 0, sf, sf)
            self.canvas.configure(width = self.imageWidth * true_sf, height = self.imageHeight * true_sf)

            scroll_limit_box = (
                - self.imageWidth * true_sf, 
                - self.imageHeight * true_sf, 
                2 * self.imageWidth * true_sf, 
                2 * self.imageHeight * true_sf
            )

            #resize items (because tkinter canvas doesn't scale text for some annoying reason!!!)
            for view_item in self.canvas.find_all():
                match self.canvas.type(view_item):
                    case "text":
                        currFont_name = self.canvas.itemcget(view_item, "font")

                        last_space_index = currFont_name.rfind(" ")
                        newFont = (
                            currFont_name[:last_space_index].replace("{", "").replace("}", ""), 
                            (int(int(currFont_name[last_space_index + 1:]) * sf))
                            )
                        
                        self.canvas.itemconfigure(view_item, font = newFont)
                    case _: #line, oval or rect
                        currLine_thickness = float(self.canvas.itemcget(view_item, "width"))
                        self.canvas.itemconfigure(view_item, width = currLine_thickness * sf)

            #readjusting scrollbar bbox and other stuff
            self.canvasContainer.scrollFrame.configure(scrollregion = scroll_limit_box)

            self.menuBar.zoom_display.configure(text = f"Zoom: {int(self.sessionData['canvasScaleFactor'] * 100)}%")

            self.update_sessionData()


    def open_file(self, filepath: str | None = None):
        if filepath == None:
            filepath = self.get_filePath()
        
        if filepath != "":
            self.title(filepath)

            self.sessionData["currOpenfile"] = filepath
            self.update_sessionData()

            self.controller.close_file()

            self.controller.open_file(filepath)

            self.imageWidth, self.imageHeight = self.controller.get_imageDimentions()

            self.sessionData["defaultSetDimentions"] = (self.imageWidth, self.imageHeight)

            if hasattr(self, "canvas"):
                self.canvas.destroy()

            self.canvas = Canvas(
                self.canvasContainer.scrollFrame, 
                width = self.imageWidth, height = self.imageHeight, 
                highlightthickness = 1, highlightcolor = "#ffffff", bg = "#ffffff"
            )

            self.canvasContainer.internal_bind(self.canvas, self.imageWidth, self.imageHeight)
            self.menuBar.config_menu_elements()

            #canvas level events
            self.canvas.bind("<Button-1>", self.start_draw)
            self.canvas.bind("<ButtonRelease-1>", self.stop_draw)
            self.canvas.bind("<B1-Motion>", self.continue_draw)
            self.canvas.bind("<Button-2>", self.toggle_precision_mode)
            self.canvas.tag_bind(ALL, "<Button-2>", self.toggle_precision_mode)

            #window level events
            self.bind("<Control-z>", lambda event: self.controller.undo())
            self.bind("<Control-y>", lambda event: self.controller.redo())

            self.bind("<Control-Shift-plus>", lambda event: self.scale_canvas(2))
            self.bind("<Control-minus>", lambda event: self.scale_canvas(0.5))

            self.bind("<Option-Up>", lambda event: self.canvasContainer.scrollFrame.yview_scroll(-1, "units"))
            self.bind("<Option-Down>", lambda event: self.canvasContainer.scrollFrame.yview_scroll(1, "units"))
            self.bind("<Option-Left>", lambda event: self.canvasContainer.scrollFrame.xview_scroll(-1, "units"))
            self.bind("<Option-Right>", lambda event: self.canvasContainer.scrollFrame.xview_scroll(1, "units"))

            self.model.subscribe(self)

            self.scale_canvas(self.sessionData["canvasScaleFactor"], init = True)
    
    def get_filePath(self):
        file_path = filedialog.askopenfilename(
            title = "Select a file", filetypes = [
                ("Avff files", "*.avff")
            ]
        )

        return file_path

    def close_file(self):
        if self.sessionData["currOpenfile"] != None:
            self.title("VectorPaintView")

            self.sessionData["currOpenfile"] = None
            self.update_sessionData()

            self.controller.close_file()

            self.menuBar.config_menu_elements()
        
            self.canvas.destroy()
            self.canvasContainer.scrollFrame.configure(scrollregion = [0, 0, 0, 0])

            #window level events
            self.unbind("<Control-z>")
            self.unbind("<Control-y>")

            self.unbind("<Control-Shift-plus>")
            self.unbind("<Control-minus>")

            self.unbind("<Option-Up>")
            self.unbind("<Option-Down>")
            self.unbind("<Option-Left>")
            self.unbind("<Option-Right>")
    
    def end_get_fileOptions(self, callback):
        set_width = self.width_entry.get()
        set_height = self.height_entry.get()

        validFlag = True
        try: 
            set_width = int(set_width)
            set_height = int(set_height)
        except:
            validFlag = False

            self.width_entry.delete(0, END)
            self.width_entry.insert(0, self.sessionData["defaultSetDimentions"][0])

            self.height_entry.delete(0, END)
            self.height_entry.insert(0, self.sessionData["defaultSetDimentions"][1])
        
        if validFlag:
            self.sessionData["defaultSetDimentions"] = set_width, set_height

            self.newFile_options.destroy()

            callback()

    def start_get_fileOptions(self, callback):
        self.newFile_options = Toplevel(self, class_ = "frame")
        self.newFile_options.title("New File Options")
        self.newFile_options.geometry("150x120")

        self.newFile_options_frame = Frame(self.newFile_options)
        self.newFile_options_frame.place(x = 0, y = 0, width = 150, height = 120)

        width, height = self.sessionData["defaultSetDimentions"]

        self.width_label = Label(self.newFile_options_frame, text = "Width", font = ("Arial", 16), anchor = NW)
        self.width_label.place(x = 5, y = 10, width = 50, height = 25)
        self.width_entry = Entry(self.newFile_options_frame, font = ("Arial", 16))
        self.width_entry.insert(0, width)
        self.width_entry.place(x = 55, y = 10, width = 60, height = 25)

        self.height_label = Label(self.newFile_options_frame, text = "Height", font = ("Arial", 16), anchor = NW)
        self.height_label.place(x = 5, y = 35, width = 50, height = 25)
        self.height_entry = Entry(self.newFile_options_frame, font = ("Arial", 16))
        self.height_entry.insert(0, height)
        self.height_entry.place(x = 55, y = 35, width = 60, height = 25)

        self.confirm_create_button = Button(
            self.newFile_options_frame, text = "Confirm", font = ("Arial", 16),
            command = callback
        )
        self.confirm_create_button.place(x = 85, y = 85, width = 60, height = 25)

    def start_create_new_file(self):
        self.start_get_fileOptions(lambda: self.end_get_fileOptions(self.end_create_new_file))

    def end_create_new_file(self):
        file_path = filedialog.asksaveasfilename(title = "Create File", filetypes = [("Avff files", "*.avff")])

        if file_path:
            self.close_file()

            self.sessionData["currOpenfile"] = file_path
            fileWidth, fileHeight = self.sessionData["defaultSetDimentions"]
            self.update_sessionData()

            self.controller.create_image_file(file_path, fileWidth, fileHeight)

            self.open_file(file_path)

    def toggle_autosave(self):
        if self.sessionData["autosave"]:
            self.sessionData["autosave"] = False
            self.menuBar.autosave_file_button.configure(text = "Auto Save ✗")
        else:
            self.sessionData["autosave"] = True
            self.menuBar.autosave_file_button.configure(text = "Auto Save ✓")

        self.controller.set_save_status(self.sessionData["autosave"])
        self.update_sessionData()

    def save_file(self):
        self.controller.save_file()


    def update_sessionData(self):
        with open("sessionData.json", "w") as f:
            dump(self.sessionData, f, indent = 4)