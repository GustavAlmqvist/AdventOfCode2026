with open("Day4/input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    input = [line.strip() for line in lines]
    
    #print("Lines:", lines)
    #print("input:", input)
    f.close()

t = 0
for s in input:
    s = s.strip()
    for n in range( 1, len( s ) + 1 ):
        if all( len( set( s[ i : : n ] ) - { '?' } ) <= 1 for i in range( n ) ):
            t += n
            break
print( t )