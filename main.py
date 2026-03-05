#compute_access_level.py

from access_control import compute_access_level, validate_access

CONTROL_NUM = 3
threshold = CONTROL_NUM * 5 # Result: 15

access_level = compute_access_level(CONTROL_NUM) # Result: 23
decision = validate_access(access_level, threshold)

# Print results
print(f"Computed Access Level: {access_level}")
print(f"Threshold Applied: {threshold}")
print(f"Final Decision: {decision}")

#media_engine.py

from access_control import compute_access_level, validate_access
from media_engine import play_count_stream

# --- Setup Data ---
CONTROL_NUM = 3 #
ARTIST_LEN = 14 # len('Malcolm_Miller')
limit = CONTROL_NUM + ARTIST_LEN # 17

# --- Mission 3 Execution ---
play_counts = []
gen = play_count_stream(limit)

for value in gen:
    play_counts.append(value)

# --- Final Aggregation for Worksheet ---
total_plays = sum(play_counts)
records_processed = len(play_counts)

print(f"Generated Play Counts: {play_counts}")
print(f"Total Plays: {total_plays}")
print(f"Number of Records Processed: {records_processed}")