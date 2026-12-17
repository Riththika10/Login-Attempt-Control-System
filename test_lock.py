
import login_skeleton as ls

ls.users.clear()

fake_time = [1000.0]
ls.now = lambda: fake_time[0]

ls.add_user("demo", "Practice-Only-Pass-1")

print("TEST 6: LOCK EXPIRY")
print("-" * 35)

for i in range(3):
    print(f"Wrong attempt {i + 1}:",
          ls.login("demo", "WrongPassword"))

print("During lock:",
      ls.login("demo", "Practice-Only-Pass-1"))

fake_time[0] += 301

print("After lock expires:",
      ls.login("demo", "Practice-Only-Pass-1"))
