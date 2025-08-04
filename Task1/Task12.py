
def encode(commands):
  res=""
  for command in commands:
    res += str(len(command))+"#"+command 
  return res

def decode(encoded_commands):
    decoded_commands = []
    i=0 
    while i < len(encoded_commands):
      j=i
      while encoded_commands[j]!= '#':
        j+=1
      length=int(encoded_commands[i:j])  
      decoded_commands.append(encoded_commands[j+1:j+1+length])
      i = j + 1 + length

    return decoded_commands    

        
           
commands= ["Push","Box,box","Push","Overtake"]
encoded_commands = encode(commands)
print(encoded_commands)
print(decode(encoded_commands))