from tables import create_tables
from crud_operations import create_user, get_user_by_id

# create_tables()

create_user('Shishir', 'aabc@google.com')

print(get_user_by_id(1))