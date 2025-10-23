#[ .AVFF ] Andrew's Vector File Format
#I am definitely copyrighting this...

#[ general info ] ----------------------------------------------------
#Header (4bytes):
# -> 2bytes: image width (int)
# -> 2bytes: image height (int)

#readFlags (1byte) {around each object}:
# -> 0b00000001: start/end
# -> 0b00000000: continue

#dataTypes:
# -> 0b00000000: line
# -> 0b00000001: rectangle
# -> 0b00000010: oval
# -> 0b00000011: text

#[ items ] --------------------------------------------------------
#Standard items (20bytes):
# -> 2bytes: id (int)
# -> 1byte: dataType
# -> 6bytes: fill colour (str: hex)
# -> 6bytes: outline colour (str: hex)
# -> 1byte: outline thickness (int)
# -> 8bytes (2byte each): coords x1, y1, x2, y2

#text (18-8465bytes):
# -> 2bytes: id (int)
# -> 1byte: dataType
# -> 1 byte: fontFamily name length
# -> 1-256bytes: fontFamily utf-8 (str)
# -> 1byte: fontsize (int)
# -> 6bytes: text colour (str: hex)
# -> 2bytes: text length (int: max 8192 characters)
# -> 0-8192bytes: text utf-8 (str)
# -> 4bytes (2byte each): coords x, y


def decode_next_item(f):
    item_id = int.from_bytes(f.read(2))

    item_data = {}

    dataType_bin = f.read(1)
    if dataType_bin == bytes([0]):
        dataType = "line"
    elif dataType_bin == bytes([1]):
        dataType = "rectangle"
    elif dataType_bin == bytes([2]):
        dataType = "oval"
    elif dataType_bin == bytes([3]):
        dataType = "text"
    
    item_data["dataType"] = dataType

    if dataType == "text":
        fontFamily_name_length = int.from_bytes(f.read(1))
        item_data["fontFamily"] = f.read(fontFamily_name_length).decode("utf-8")
        item_data["fontsize"] = int.from_bytes(f.read(1))
        item_data["textColour"] = "#" + f.read(6).decode("utf-8")
        text_length = int.from_bytes(f.read(2))
        item_data["text"] = f.read(text_length).decode("utf-8")
        item_data["coords"] = [int.from_bytes(f.read(2)), int.from_bytes(f.read(2))]
    else:
        item_data["fillColour"] = "#" + f.read(6).decode("utf-8")
        item_data["outlineColour"] = "#" + f.read(6).decode("utf-8")
        item_data["outlineThickness"] = int.from_bytes(f.read(1))
        item_data["coords"] = [int.from_bytes(f.read(2)), int.from_bytes(f.read(2)), int.from_bytes(f.read(2)), int.from_bytes(f.read(2))]

    return item_id, item_data

def encode_item(item_id, item_data):
    bin_item_data = item_id.to_bytes(2)

    match item_data["dataType"]:
        case "line":
            bin_item_data += bytes([0])
        case "rectangle":
            bin_item_data += bytes([1])
        case "oval":
            bin_item_data += bytes([2])
        case "text":
            bin_item_data += bytes([3])

    if item_data["dataType"] == "text":
        bin_item_data += len(item_data["fontFamily"]).to_bytes(1)
        bin_item_data += item_data["fontFamily"].encode("utf-8")
        bin_item_data += item_data["fontsize"].to_bytes(1)
        bin_item_data += item_data["textColour"][1: ].encode("utf-8")
        bin_item_data += len(item_data["text"]).to_bytes(2)
        bin_item_data += item_data["text"].encode("utf-8")
        x1, y1 = item_data["coords"]
        bin_item_data += int(x1).to_bytes(2) + int(y1).to_bytes(2)
    else:
        bin_item_data += item_data["fillColour"][1: ].encode("utf-8")
        bin_item_data += item_data["outlineColour"][1: ].encode("utf-8")
        bin_item_data += item_data["outlineThickness"].to_bytes(1)
        x1, y1, x2, y2 = item_data["coords"]
        bin_item_data += int(x1).to_bytes(2) + int(y1).to_bytes(2) + int(x2).to_bytes(2) + int(y2).to_bytes(2)

    return bin_item_data


def load(f) -> dict:
    if int.from_bytes(f.read(1)):
        data = {
            "header": {
                "width": int.from_bytes(f.read(2)), 
                "height": int.from_bytes(f.read(2))
            }, 
            "items": {}
        }

        while not int.from_bytes(f.read(1)):
            item_id, item_data = decode_next_item(f)

            data["items"][item_id] = item_data
    
    return data

def dump(f, data: dict):
    bin_data = bytes([1])

    bin_data += data["header"]["width"].to_bytes(2)
    bin_data += data["header"]["height"].to_bytes(2)

    for item_id in data["items"].keys():
        bin_data += bytes([0])
        bin_data += encode_item(item_id, data["items"][item_id])

    bin_data += bytes([1])

    f.write(bin_data)

#Testing stuff ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_data = {
        "header": {
            "width": 600, 
            "height": 400
        }, 
        "items": {}
    }

    test_data1 = {
        "header": {
            "width": 600, 
            "height": 400
        }, 
        "items": {
           123: {
                "dataType": "line", 
                "fillColour": "#ffffff", 
                "outlineColour": "#000000", 
                "outlineThickness": 5, 
                "coords": [10, 20, 50, 80]
            } 
        }
    }

    with open("image.avff", "wb") as f:
        dump(f, test_data)

    with open("image.avff", "rb") as f:
        print(load(f))
#---------------------------------------------------------------------------------------