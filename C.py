def squares_in_range(start, end):
    squares = [n**2 for n in range(start, end+1)]
    odd_squares = [sq for sq in squares if sq % 2 != 0]
    even_squares = [sq for sq in squares if sq % 2 == 0]
    
    return squares, odd_squares, even_squares

# Example usage
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

squares, odd_squares, even_squares = squares_in_range(start, end)

print(f"Squares from {start} to {end}: {squares}")
print(f"Odd squares: {odd_squares}")
print(f"Even squares: {even_squares}")
