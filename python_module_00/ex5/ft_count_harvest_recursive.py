def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    i = 1

    def ft_recursive(nb, i):
        if i <= nb:
            print("Day", i)
            ft_recursive(nb, i + 1)
    ft_recursive(days, i)
    print("Harvest time!")
