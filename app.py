from flask import Flask, request  # ✅ added request import

app = Flask(__name__)

@app.route('/')
def add_numbers():
    num1 = request.args.get('num1')
    num2 = request.args.get('num2')

    # If both numbers are provided, calculate the sum
    if num1 and num2:
        try:
            total = int(num1) + int(num2)
            result = f"<p>Sum: {total}</p>"
        except ValueError:
            result = "<p style='color:red;'>Please enter valid numbers.</p>"
    else:
        result = ""

    return f"""
        <form method='GET'>
            <input name='num1' placeholder='Enter first number here'/>
            <input name='num2' placeholder='Enter second number'/>
            <button type='submit'>Add</button>
        </form>
        {result}
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
