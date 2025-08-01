import base64

class Codec():

    def encode(self,list_of_commands):
        string = ' '.join(list_of_commands)
        encoded_string = base64.b64encode(string.encode())
        return encoded_string
    def decode(self, encoded_string):
        string = base64.b64decode(encoded_string).decode()
        list_of_commands = string.split()
        return list_of_commands
    
commands = ["Push","Box,box","Push","Overtake"]

codec = Codec()
encoded_str = codec.encode(commands)
print("Encoded string:", encoded_str)
decoded_list = codec.decode(encoded_str)
print("Decoded list:", decoded_list)