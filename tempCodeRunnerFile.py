from interval_timer import IntervalTimer

# Run the loop for exactly 5 intervals of 0.5 seconds each
for interval in IntervalTimer(0.5, stop=5):
    print(interval)
    # Your code here   