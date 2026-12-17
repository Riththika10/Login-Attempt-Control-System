\# Login Attempt Control System



\## Project Overview

This project is developed as part of the VirtualWorks Cyber Security Internship - Task 5.



The Login Attempt Control System protects user accounts by securely verifying passwords and preventing repeated failed login attempts.



\## Security Features

1\. Passwords are stored using salted PBKDF2-HMAC SHA-256 hashes.

2\. Password verification uses secure hash comparison.

3\. An account is locked after 3 consecutive failed login attempts.

4\. The account remains locked for 5 minutes.

5\. Remaining lock time is displayed to the user.

6\. Failed attempts are reset after successful login.

7\. The same error message is displayed for unknown usernames and incorrect passwords.

8\. Login attempts are recorded in a log file.

9\. Passwords and password hashes are never written to the log file.

10\. Each user has an independent account lock.



\## Requirements

\- Python 3

\- No external packages required.



\## How to Run



1\. Open the project folder in PowerShell.

2\. Run the following command:



```bash

py login\_skeleton.py

```



3\. Enter the practice username:



```text

demo

```



4\. Practice password:



```text

Practice-Only-Pass-1

```



\*\*Note:\*\* These are demonstration credentials for testing only.



\## Test Results



| Test | Description | Result |

|---|---|---|

| 1 | Successful login | PASS |

| 2 | Two incorrect attempts | PASS |

| 3 | Failed counter reset after successful login | PASS |

| 4 | Account lock after 3 failed attempts | PASS |

| 5 | Correct password refused during lock | PASS |

| 6 | Account unlock after 5 minutes | PASS |

| 7 | Same error for unknown username | PASS |

| 8 | Password storage security | PASS |

| 9 | Secure login attempt logging | PASS |

| 10 | Independent multiple-user security | PASS |



\## Project Files

\- `login\_skeleton.py` - Main login security program.

\- `test\_lock.py` - Account lock expiry test.

\- `test\_multi\_user.py` - Multiple user security test.

\- `login\_attempts.log` - Login activity log.

\- `test\_plan.md` - Test plan.

\- `logging\_notes.md` - Logging guidelines.



\## Conclusion

The Login Attempt Control System successfully implements password security, account lockout, login monitoring, and multiple-user protection. All 10 tests passed.

