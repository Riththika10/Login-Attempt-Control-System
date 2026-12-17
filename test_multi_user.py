
import login_skeleton as ls

ls.users.clear()

fake_time = [1000.0]
ls.now = lambda: fake_time[0]

ls.add_user("demo", "Practice-Only-Pass-1")
ls.add_user("student2", "Student-Only-Pass-2")

print("TEST 10: MULTIPLE USER SECURITY")
print("-" * 40)

# Lock demo account
for i in range(3):
    print("Demo attempt", i + 1,
          ls.login("demo", "WrongPassword"))

# Check demo is locked
print("Demo during lock:",
      ls.login("demo", "Practice-Only-Pass-1"))

# Check second user can still login
print("Student2 login:",
      ls.login("student2", "Student-Only-Pass-2"))
