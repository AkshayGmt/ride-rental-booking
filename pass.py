from werkzeug.security import generate_password_hash, check_password_hash

# Saving
hashed_password = generate_password_hash(password)
passenger.password = hashed_password

# Checking
check_password_hash(passenger.password, password)
