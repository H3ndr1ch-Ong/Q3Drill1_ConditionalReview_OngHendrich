from pyscript import document

# Function to compute the average of two scores
def compute_average(event=None):
    # Retrieve input values safely (default to 0 if empty)
    s1 = int(document.getElementById("score1").value or 0)
    s2 = int(document.getElementById("score2").value or 0)
    avg = (s1 + s2) / 2

    # Check if passed or failed
    if avg >= 75:
        message = f"Average: {avg:.2f} ✅ Passed! Keep it up!"
    else:
        message = f"Average: {avg:.2f} ❌ Failed! Study harder, and work harder, and stay better!"

    # Display result
    document.getElementById("result").innerText = message