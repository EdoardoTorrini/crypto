MESSAGE = "ABCDEFGHILMNOPQRSTUVZ"

# raise exception if at least one char is lowercase
assert all([x.isupper() for x in MESSAGE])

# raise exception 
assert MESSAGE.startswith('A')
