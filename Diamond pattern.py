def rows(letter):
    alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if letter.upper() in alphabet:
        number= alphabet.index(letter.upper())
        rownumber=(number+1)*2-1
        result=[] 
        for i in range(rownumber):
            if i<=number:
                current_char=alphabet[i]
                for j in range(rownumber):
                    if j==number+i or j==number-i:
                        result.append(current_char)
                    else:
                        result.append(".")
            else:
                current_char=alphabet[rownumber-i-1]
                for j in range(rownumber):
                    if j==number+(rownumber-i-1) or j==number-(rownumber-i-1):
                        result.append(current_char)
                    else:
                        result.append(".")
            result.append("\n")
        return "".join(result)
    else:
        return "Invalid input"

letter= input("Enter a letter: ")
print(rows(letter))
