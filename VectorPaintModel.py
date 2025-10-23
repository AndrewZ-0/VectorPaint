from avff import load, dump

class VectorPaintModel:
    def __init__(self):
        self.observers = []

        self.filepath = None
        self.autosave_status = False

    def open_file(self, filepath):
        self.filepath = filepath
        with open(filepath, "rb") as f:
            self.image_data = load(f)

        self.next_item_tagid = 1 #tkinter item items start with 1 for some reason!!!

        item_keys = list(self.image_data["items"].keys())
        for item_key in item_keys:
            if self.next_item_tagid != item_key:
                self.image_data["items"][self.next_item_tagid] = self.image_data["items"][item_key]
                del self.image_data["items"][item_key]
                
            self.next_item_tagid += 1

    
    def close_file(self):
        self.filepath = None
        self.image_data = {}

        for i in range(len(self.observers)):
            self.observers[i][1] = False

    def subscribe(self, conn):
        observer_objs = [observer[0] for observer in self.observers]
        if not (conn in observer_objs):
            self.observers.append([conn, True])
            self.call_initialise_items()
        else:
            conn_index = observer_objs.index(conn) 
            if not self.observers[conn_index][1]:
                self.observers[conn_index][1] = True
                self.call_initialise_items()

    def call_initialise_items(self):
        item_keys = list(self.image_data["items"].keys())
        for item_key in item_keys:
            self.notify_create_item(self.image_data["items"][item_key])


    def notify_create_item(self, item_data):
        for observer in self.observers:
            observer[0].create_viewItem(item_data)
    
    def notify_delete_item(self, item_tagid):
        for observer in self.observers:
            observer[0].delete_viewItem(item_tagid)
    
    def notify_config_text(self, item_tagid, new_text):
        for observer in self.observers:
            observer[0].config_text(item_tagid, new_text)


    def create_item(self, item_data):
        dataType = item_data["dataType"]

        match dataType:
            case "text":
                self.image_data["items"][self.next_item_tagid] = {
                    "dataType": dataType, 
                    "fontFamily": item_data["fontFamily"], 
                    "fontsize": item_data["fontsize"], 
                    "text": item_data["text"], 
                    "textColour": item_data["textColour"], 
                    "coords": item_data["coords"]
                }
            case _:
                self.image_data["items"][self.next_item_tagid] = {
                    "dataType": dataType, 
                    "fillColour": item_data["fillColour"], 
                    "outlineColour": item_data["outlineColour"], 
                    "outlineThickness": item_data["outlineThickness"], 
                    "coords": item_data["coords"]
                }
        
        self.next_item_tagid += 1

        self.update_image_data()

        self.initialising_item = None
    
    def reconfig_text(self, item_tagid, new_text):
        self.image_data["items"][item_tagid]["text"] = new_text
        self.update_image_data()

    def delete_item(self, item_tagid):
        del self.image_data["items"][item_tagid] 
        self.update_image_data()
    

    def request_item_data(self, item_tagid):
        return self.image_data["items"][item_tagid]

    def get_imageDimentions(self):
        return self.image_data["header"]["width"], self.image_data["header"]["height"]
    
    def get_current_item_id(self):
        return self.next_item_tagid - 1
    
    def set_save_status(self, autosave_status: bool):
        self.autosave_status = autosave_status
    

    def update_image_data(self, force_save: bool = False):
        if self.autosave_status or force_save:
            with open(self.filepath, "wb") as f:
                dump(f, self.image_data)

    
    def create_image_file(self, file_path, fileWidth, fileHeight):
        self.filepath = file_path

        self.image_data = {
            "header": {
                "width": fileWidth, 
                "height": fileHeight
            }, 
            "items": {}
        }

        self.update_image_data(True)



