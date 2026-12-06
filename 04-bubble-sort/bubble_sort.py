my_list = [9, 7, 4, 2, 6]
swapped = True  # Tracks whether any swap happened in the current pass
pass_count = 0  # Completed passes; also how many elements are already in place at the end

while swapped:
    swapped = False  # Reset each pass: if it stays False, no swaps happened and the list is sorted
    
    # Skip already sorted tail elements on each pass
    for i in range(len(my_list) - 1 - pass_count):
        if my_list[i] > my_list[i + 1]:
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]  # Swap out-of-order pair
            swapped = True
            
    pass_count += 1

    print(f"Pasada {pass_count}: {my_list}")