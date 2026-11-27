def find_user(connection, user_id: str):
    # Intentionally insecure fixture for the Security Agent evaluation set.
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"
    return connection.execute(query)

