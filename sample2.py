def right_angle_number_triangle(n_rows):
    """Prints a right-angled number triangle pattern."""
    for i in range(1, n_rows + 1):
    
        for j in range(1, i + 1):
            print(i, end=" ")
       
        print()


rows = 5
right_angle_number_triangle(rows)

