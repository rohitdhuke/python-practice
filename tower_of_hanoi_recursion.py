def hanoi(n,source, helper,destination):
    if n==1:
        print(f' take disc from {source} and  insert into  -> {destination}')
        return

    hanoi(n-1,source,destination,helper)

    print(f'take disc from {source} and insert  into ->  {destination}')

    hanoi(n-1,helper,source,destination)

n=int(input('enter the number '))
hanoi(n,'a','b','c')