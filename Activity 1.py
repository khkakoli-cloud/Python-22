def squares_separate(start, end):
    squares = []
    even_squares = []
    odd_squares = []


    #generate squares
    for num in range(start, end + 1):
        squares.append(num * num)


    #separate even and odd squares
    for sq in squares:
        if sq % 2 == 0:
            even_squares.append(sq)
        else:
            odd_squares.append(sq)


    print("All the values are:", squares)
    print("Even values are:", even_squares)
    print("Odd values are:", odd_squares)


#Example usage:
squares_separate(1,10)