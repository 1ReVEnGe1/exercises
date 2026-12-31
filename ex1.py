def calculator(n, m , li):
    
    sub_lists = []
    final_list = []
    
    is_bakhshpazir = n % m == 0
    print(is_bakhshpazir)
    
    number_of_iteration = n // m + 1
    
    if is_bakhshpazir:
        number_of_iteration = n // m 
    
    for i in range(number_of_iteration):
        sub_lists.append(li[i*m : i*m + m])
    
    for li in sub_lists:
        final_list.append(sum(li))
    
    final = 0
    for i, item in enumerate(final_list):
        if i % 2 == 0:
            final += item
        else:
            final -= item
            
    return final
        
    

    

print(calculator(8, 1, [1, 2, 3, 4, 5, 6, 7, 8])) 