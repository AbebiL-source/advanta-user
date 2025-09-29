users = {}
next_id = 0
def register (email, name, password):
    if "@" not in email:
        return {"status": "error", "message": "Email must contain '@'"}
    
    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True
            break

    if len(password) < 8 or not has_digit:
        return {"status": "error", "message": "password must be at least 8 characters long and contain at least one digit"}
   
    for user in users.values():
        if user ["email"] == email:
            return {"status": "error", "message": "User email already taken"}
        for user in users.values():
            if user["email"] == email:
                return {"status": "error", "message": "User email already taken"}
       
        global next_id
        users[next_id] = {
            "id": next_id,
            "email": email,
            "name": name,
            "password": password,
            "is_admin": False
        }
        next_id += 1
        return {"status": "success", "message": "User registered successfully", "user_id": next_id -1}
    
def login(email, password):
    for user_id, user in users.items():
        if user["email"] == email and user["password"] == password:
            return {"status": "success", "message": "Login successful", "user_id": user_id}
        return {"status": "error", "message": "Invalid email or password"}
def remove_user(user_id):
    if user_id in users:
        del users[user_id]
        return {"status": "success", "message": "User removed successfully"}
    return {"status": "error", "message": "User not found"}
def list_users():
    user_list = []
    for user_id, user in users.items():
        user_list.append({
            "id": user_id,
            "email": user["email"],
            "name": user["name"]
        })
    return user_list
def update_password(user_id,old_password,new_password):
    if user_id not in users:
        return {"status": "error", "message": "User not found"}
    user = users[user_id]
    if user["password"] != old_password:
        return {"status": "error", "message": "Old password is incorrect"}
    
    has_digit = False
    for char in new_password:
        if char.isdigit():
            has_digit = True
            break
    if len(new_password) < 8 or not has_digit:
        return {"status": "error", "message": "New password must be at least 8 characters long and contain at least one digit"}
    
    user["password"] = new_password
    return {"status": "success", "message": "Password updated succcessfully"}



        

