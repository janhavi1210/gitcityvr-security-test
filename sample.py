# GitCityVR Security Verification Test

# 1. Hardcoded Secret
password = "test_password_123"

# 2. Dangerous eval
user_input = "print('Hello')"
result = eval(user_input)

# 3. Dangerous exec
exec("print('Testing GitCityVR')")

# 4. Possible SQL Injection
cursor.execute("SELECT * FROM users WHERE id = %s" % user_id)

# 5. Possible XSS
element.innerHTML = user_input

# 6. Possible Path Traversal
open(request.args.get('file'))

# 7. Insecure TLS
requests.get(url, verify=False)

# 8. Insecure Random
token = random.randint(0, 999999)