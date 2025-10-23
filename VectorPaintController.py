#Actions:
# -> CREATE, <item_tagid>, <item data snapshot>
# -> DELETE, <item_tagid>, <item data snapshot>
# -> SET <attribute>, <item_tagid>, [<old data snapshot>, <new data snapshot>]

#<attribute>
# -> text

# -> coords (not yet implemented)

class ActionStack:
    def __init__(self):
        self.__stack = []
    
    def push(self, data: list):
        self.__stack.append(data)
    
    def pop(self):
        data  = self.__stack[-1]
        del self.__stack[-1]

        return data
    
    def nuke(self, start):
        del self.__stack[-(start + 1): ]

    def seek(self, i):
        return self.__stack[-(i + 1)]
    
    def len(self):
        return len(self.__stack)
    
    def set_tagid(self, i, new_tagid):
        self.__stack[-(i + 1)][1] = new_tagid
    
    #for testing
    #def print(self):
    #    print(self.__stack)


class VectorPaintController:
    def __init__(self, model):
        self.model = model

        self.action_stack = ActionStack()
        self.snapshot_position = 0
    
    def push_action(self, command, item_tagid, data):
        if self.snapshot_position > 0:
            self.action_stack.nuke(self.snapshot_position - 1)
            self.snapshot_position = 0

        self.action_stack.push([command, item_tagid, data])

    #View requests to model
    def create_item(self, item_tagid, item_data):
        self.model.create_item(item_data)

        item_data_snapshot = self.model.request_item_data(item_tagid)
        self.push_action("CREATE", item_tagid, item_data_snapshot)
    
    def delete_item(self, item_tagid):
        item_data_snapshot = self.model.request_item_data(item_tagid)
        self.push_action("DELETE", item_tagid, item_data_snapshot)

        self.model.delete_item(item_tagid)
    
    def reconfig_text(self, item_tagid, new_text):
        old_text = self.model.request_item_data(item_tagid)["text"]
        self.push_action("SET text", item_tagid, [old_text, new_text])

        self.model.reconfig_text(item_tagid, new_text)

    #Controller based changes with no new entries to action stack
    def quick_create_item(self, item_data_snapshot):
        self.model.create_item(item_data_snapshot)
        self.model.notify_create_item(item_data_snapshot)

        self.action_stack.set_tagid(self.snapshot_position, self.model.get_current_item_id())
    
    def quick_delete_item(self, item_id):
        self.model.delete_item(item_id)
        self.model.notify_delete_item(item_id)

    def quick_config_text(self, item_tagid, new_text):
        self.model.reconfig_text(item_tagid, new_text)
        self.model.notify_config_text(item_tagid, new_text)

    #Undo/redo
    def undo(self):
        if self.snapshot_position < self.action_stack.len():
            command, item_tagid, item_data_snapshot = self.action_stack.seek(self.snapshot_position)

            match command:
                case "CREATE":
                    self.quick_delete_item(item_tagid)
                case "DELETE":
                    self.quick_create_item(item_data_snapshot)
                case _:
                    _, attr = command.split(" ")

                    match attr:
                        case "text":
                            self.quick_config_text(item_tagid, item_data_snapshot[0])
            
            self.snapshot_position += 1

    def redo(self):
        if self.snapshot_position > 0:
            self.snapshot_position -= 1

            command, item_tagid, item_data_snapshot = self.action_stack.seek(self.snapshot_position)

            match command:
                case "CREATE":
                    self.quick_create_item(item_data_snapshot)
                case "DELETE":
                    self.quick_delete_item(item_tagid)
                case _:
                    _, attr = command.split(" ")

                    match attr:
                        case "text":
                            self.quick_config_text(item_tagid, item_data_snapshot[1])

    #Getting data
    def get_imageDimentions(self):
        return self.model.get_imageDimentions()
    
    def get_item_data(self, item_tagid):
        return None
    
    #opening and closing file
    def open_file(self, filepath):
        self.model.open_file(filepath)
    
    def close_file(self):
        self.model.close_file()
    
    #saving data
    def set_save_status(self, autosave_status):
        self.model.set_save_status(autosave_status)
    
    def save_file(self):
        self.model.update_image_data(force_save = True)

    
    #creating file
    def create_image_file(self, file_path, fileWidth, fileHeight):
        self.model.create_image_file(file_path, fileWidth, fileHeight)
