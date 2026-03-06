filename = "new_discovery.txt"
f = open(filename, "w")
f.write(
    "=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n\n"
    f"Initializing new storage unit: {filename}\n"
    "Storage unit created successfully...\n\n"
    "Inscribing preservation data...\n"
    "[ENTRY 001] New quantum algorithm discovered\n"
    "[ENTRY 002] Efficiency increased by 347%\n"
    "[ENTRY 003] Archived by Data Archivist trainee\n\n"
    "Data inscription complete. Storage unit sealed.\n"
    "Archive 'new_discovery.txt' ready for long-term preservation."
)
f.close()
f = open(filename, "r")
print(f.read())
f.close()
