import sys

print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

str1 = input("Input Stream active. Enter archivist ID:")
str2 = input("Input Stream active. Enter status report:")
print()
print(f"[STANDARD] Archive status from {str1}: {str2}")
print("[ALERT] System diagnostic: Communication "
      "channels verified", file=sys.stderr)
print("[STANDARD] Data transmission complete\n")
print("Three-channel communication test successful.")
