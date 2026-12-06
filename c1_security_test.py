@"
import subprocess


def security_effectiveness_test(user_input):
    result = subprocess.run(
        user_input,
        shell=True,
        capture_output=True,
        text=True
    )

    return result.stdout
"@ | Set-Content "c1_security_test.py"