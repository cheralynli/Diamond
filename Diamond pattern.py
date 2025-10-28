def rows(letter):
    alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if letter.upper() in alphabet:
        n = ord(letter.upper()) - 65
        result=[] 
        
        # Build complete top half
        for i in range(n + 1):
            row_chars = []
            for j in range(2 * n + 1):  # Correct width
                left_pos = n - i
                right_pos = n + i
                if j == left_pos or j == right_pos:
                    row_chars.append(chr(65 + i))
                else:
                    row_chars.append(".")
            result.append("".join(row_chars))
        
        # Create bottom half and combine
        bottom_half = result[-2::-1]
        return "\n".join(result + bottom_half)
    else:
        return "Invalid input"

letter= input("Enter a letter: ")
print(rows(letter))
