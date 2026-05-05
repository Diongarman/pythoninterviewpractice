user = {"id": 42, "username": "jdoe", "email": "jdoe@example.com", "password": "s3cr3t", "joined": "2021-03-15"}
extract = ["id", "username", "email"]

d = {k:user[k] for k in extract}

print(d)