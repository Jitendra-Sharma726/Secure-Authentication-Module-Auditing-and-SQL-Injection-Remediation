import sqlite3

def check_login(username, password):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # VULNERABILITY: Building the SQL query using Python f-strings.
    # This directly injects whatever the user types into the database command.
    # TODO: Refactor this query
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    # Execute the query
    cursor.execute(query)
    result = cursor.fetchone()
    
    conn.close()
    return (result is not None)

if __name__ == "__main__":
    print("=== Secure Login Portal ===")
    user = input("Username: ").strip()
    pwd  = input("Password: ").strip()
    
    if check_login(user, pwd):
        print("Login successful! 🎉")
    else:
        print("Login failed: Invalid credentials.")


        
