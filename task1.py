def even_squares(numbers):
    for n in numbers:
        if n % 2 == 0:
            yield n * n


evens = even_squares(range(10))
print(list(evens))

squares = [n * n for n in range(5)]
print(max(squares))
print(sum(squares))



     

        