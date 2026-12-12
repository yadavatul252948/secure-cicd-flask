def security_effectiveness_test(user_input):
    # Controlled security test case:
    # intentionally unsafe use of eval() for SAST detection testing.
    result = eval(user_input)

    return result