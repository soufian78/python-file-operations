def test_function(filename: str) -> None:

    try:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        with open(filename, "r") as f:
            f.read()
        print("SUCCESS: Archive recovered -"
              " ``Knowledge preserved for humanity''")
        print("STATUS: Normal operations resumed\n")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained\n")


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    test_function("lost_archive.txt")
    test_function("classified_vault.txt")
    test_function("standard_archive.txt")
    print("All crisis scenarios handled successfully. Archives secure.")


main()
